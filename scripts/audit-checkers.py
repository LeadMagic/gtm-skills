#!/usr/bin/env python3
"""Exercise every skill-local deliverable checker against its own blank template."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TIMEOUT_SECONDS = 5


def headings_only_skeleton(template: Path) -> str:
    """Extract H1/H2 headings outside code fences to build a hollow skeleton."""
    lines = template.read_text(encoding="utf-8", errors="replace").splitlines()
    in_code = False
    headings: list[str] = []
    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code and re.match(r"^#{1,2}\s+\S", line):
            headings.append(line.strip())
    if not headings:
        headings = ["## Context", "## Summary", "## Quality Check"]
    return "\n\n".join(headings) + "\n"


def main() -> int:
    failures: list[str] = []
    checkers = sorted(SKILLS.glob("*/*/scripts/check-output.py"))

    for checker in checkers:
        skill_dir = checker.parents[1]
        template = skill_dir / "templates" / "output-template.md"
        rel = checker.relative_to(ROOT)

        try:
            compile(checker.read_text(encoding="utf-8"), str(rel), "exec")
        except SyntaxError as error:
            failures.append(f"{rel}: syntax error: {error}")
            continue

        if not checker.stat().st_mode & 0o100:
            failures.append(f"{rel}: is not executable")

        try:
            usage = subprocess.run(
                [sys.executable, str(checker)],
                cwd=skill_dir,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_SECONDS,
                check=False,
            )
            if usage.returncode != 2:
                failures.append(f"{rel}: no-argument usage exit was {usage.returncode}, expected 2")

            blank = subprocess.run(
                [sys.executable, str(checker), str(template)],
                cwd=skill_dir,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_SECONDS,
                check=False,
            )
            if blank.returncode != 1:
                failures.append(
                    f"{rel}: unfilled output-template exit was {blank.returncode}, expected 1"
                )

            with tempfile.NamedTemporaryFile(
                "w", encoding="utf-8", suffix=".md", delete=False
            ) as tmp:
                tmp.write(headings_only_skeleton(template))
                skeleton_path = Path(tmp.name)
            try:
                hollow = subprocess.run(
                    [sys.executable, str(checker), str(skeleton_path)],
                    cwd=skill_dir,
                    capture_output=True,
                    text=True,
                    timeout=TIMEOUT_SECONDS,
                    check=False,
                )
            finally:
                skeleton_path.unlink(missing_ok=True)
            if hollow.returncode != 1:
                failures.append(
                    f"{rel}: headings-only skeleton exit was {hollow.returncode}, expected 1"
                )
        except subprocess.TimeoutExpired:
            failures.append(f"{rel}: exceeded {TIMEOUT_SECONDS}s timeout")

    if failures:
        print(f"Checker audit failed: {len(failures)} issue(s)")
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print(
        f"Checker audit passed: {len(checkers)} executable checkers reject usage errors, "
        "unfilled templates, and headings-only skeletons."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
