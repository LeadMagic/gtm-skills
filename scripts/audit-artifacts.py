#!/usr/bin/env python3
"""Audit the complete packaged artifact surface under skills/."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
RESOURCE_DIRS = {"references", "templates", "scripts", "assets"}
JUNK_NAMES = {".DS_Store", "Thumbs.db"}
JUNK_SUFFIXES = {".orig", ".rej", ".swp", ".tmp", "~"}
MIN_SIZES = {"references": 300, "templates": 200, "scripts": 100}
ALLOWED_ASSET_SUFFIXES = {".csv", ".sql", ".json", ".yaml", ".yml"}
MUTATING_SQL_RE = re.compile(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE)\b", re.IGNORECASE)
SQL_COMMENT_OR_STR_RE = re.compile(
    r"--[^\n]*|/\*[\s\S]*?\*/|'(?:''|[^'])*'",
)
SQL_COMMENT_RE = re.compile(r"--[^\n]*|/\*[\s\S]*?\*/")


def kind(path: Path) -> str:
    relative = path.relative_to(SKILLS_DIR)
    if path.name == "SKILL.md":
        return "entrypoints"
    for candidate in RESOURCE_DIRS:
        if candidate in relative.parts[2:]:
            return candidate
    return "other"


def is_fixture_file(relative: Path) -> bool:
    return len(relative.parts) > 3 and "fixtures" in relative.parts[3:]


def validate_asset(path: Path, relative: Path) -> list[str]:
    errors: list[str] = []
    suffix = path.suffix.lower()

    if suffix == ".md":
        return [f"markdown is forbidden in assets/ (move to references/ or templates/): {relative}"]
    if suffix not in ALLOWED_ASSET_SUFFIXES:
        return [
            f"unsupported asset extension '{path.suffix}' in assets/ "
            f"(allowed: .csv, .sql, .json, .yaml, .yml): {relative}"
        ]

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return [f"asset is not valid UTF-8 ({exc}): {relative}"]

    if suffix == ".json":
        try:
            json.loads(text)
        except json.JSONDecodeError as exc:
            errors.append(f"invalid JSON asset ({exc}): {relative}")

    elif suffix == ".csv":
        try:
            rows = list(csv.reader(text.splitlines()))
        except csv.Error as exc:
            return [f"invalid CSV asset ({exc}): {relative}"]
        if len(rows) < 2:
            errors.append(f"CSV asset must have a header and at least 1 data row: {relative}")
        else:
            header = rows[0]
            if not header or all(not cell.strip() for cell in header):
                errors.append(f"CSV asset has an empty header row: {relative}")
            expected_cols = len(header)
            for row_num, row in enumerate(rows[1:], start=2):
                if len(row) != expected_cols:
                    errors.append(
                        f"CSV asset row {row_num} has {len(row)} column(s), expected {expected_cols}: {relative}"
                    )
                    break

    elif suffix == ".sql":
        non_comment = SQL_COMMENT_RE.sub("", text).strip()
        if not non_comment:
            errors.append(f"SQL asset is empty outside comments: {relative}")
        elif not is_fixture_file(relative):
            stripped = SQL_COMMENT_OR_STR_RE.sub(
                lambda m: "''" if m.group(0).startswith("'") else " ",
                text,
            )
            match = MUTATING_SQL_RE.search(stripped)
            if match:
                errors.append(
                    f"mutating SQL keyword '{match.group(1).upper()}' forbidden in assets/ "
                    f"outside assets/fixtures/: {relative}"
                )

    return errors


def main() -> int:
    errors: list[str] = []
    skill_files = sorted(SKILLS_DIR.rglob("SKILL.md"))
    skill_roots = {path.parent for path in skill_files}
    package_files = sorted(path for path in SKILLS_DIR.rglob("*") if path.is_file())

    for skill_file in skill_files:
        relative = skill_file.relative_to(SKILLS_DIR)
        if len(relative.parts) != 3:
            errors.append(f"non-discoverable skill path: {relative}")
            continue
        root = skill_file.parent
        required = (
            root / "references" / "framework-notes.md",
            root / "templates" / "output-template.md",
            root / "scripts" / "check-output.py",
        )
        for required_file in required:
            if not required_file.is_file():
                errors.append(f"missing required artifact: {required_file.relative_to(ROOT)}")

    asset_skills: set[tuple[str, str]] = set()
    for path in package_files:
        relative = path.relative_to(SKILLS_DIR)
        if path.is_symlink():
            errors.append(f"symlink is not portable: {relative}")
        if path.name in JUNK_NAMES or "__pycache__" in relative.parts or path.suffix == ".pyc":
            errors.append(f"cache or platform junk file: {relative}")
        if any(path.name.endswith(suffix) for suffix in JUNK_SUFFIXES):
            errors.append(f"temporary or merge-residue file: {relative}")
        if path.stat().st_size == 0:
            errors.append(f"empty packaged file: {relative}")

        owners = [root for root in skill_roots if root == path or root in path.parents]
        if len(owners) != 1:
            errors.append(f"file does not belong to exactly one skill: {relative}")

        file_kind = kind(path)
        if path.name != "SKILL.md" and file_kind == "other":
            errors.append(f"artifact outside references/templates/scripts/assets: {relative}")
        minimum = MIN_SIZES.get(file_kind)
        if minimum and not is_fixture_file(relative) and path.stat().st_size < minimum:
            errors.append(
                f"thin {file_kind} artifact ({path.stat().st_size} < {minimum} bytes): {relative}"
            )
        if file_kind == "scripts" and path.suffix in {".py", ".sh"} and not (path.stat().st_mode & 0o111):
            errors.append(f"script is not executable: {relative}")
        if file_kind == "assets":
            asset_skills.add((relative.parts[0], relative.parts[1]))
            errors.extend(validate_asset(path, relative))

    counts = Counter(kind(path) for path in package_files)
    expected_entrypoints = len(skill_files)
    if counts["entrypoints"] != expected_entrypoints:
        errors.append(
            f"entrypoint count {counts['entrypoints']} != discovered skills {expected_entrypoints}"
        )

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        print(f"Artifact audit failed: {len(errors)} error(s)")
        return 1

    ordered = ("entrypoints", "references", "templates", "scripts", "assets", "other")
    breakdown = ", ".join(f"{name}={counts[name]}" for name in ordered)
    print(
        f"Artifact audit passed: {len(skill_files)} skills, {len(package_files)} files "
        f"({breakdown}; asset_skills={len(asset_skills)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
