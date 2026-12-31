#!/usr/bin/env python3
"""Fail CI when commits include AI coding agent trailers."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

# Share a single is_blocked_trailer definition with the commit-msg hooks.
_STRIP_PATH = Path(__file__).resolve().with_name("strip-commit-trailers.py")
_spec = importlib.util.spec_from_file_location("strip_commit_trailers", _STRIP_PATH)
if _spec is None or _spec.loader is None:
    raise SystemExit(f"Cannot load {_STRIP_PATH}")
_strip_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_strip_module)
is_blocked_trailer = _strip_module.is_blocked_trailer


def git_config_value(key: str) -> str:
    proc = subprocess.run(
        ["git", "config", "--get", key],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else ""


def commits_to_check() -> list[tuple[str, str]]:
    """Check commits on this branch not on origin/main, else HEAD only."""
    base = subprocess.run(
        ["git", "merge-base", "HEAD", "origin/main"],
        capture_output=True,
        text=True,
        check=False,
    )
    if base.returncode == 0 and base.stdout.strip():
        rev_range = f"{base.stdout.strip()}..HEAD"
    else:
        rev_range = "HEAD"
    log = subprocess.run(
        ["git", "log", rev_range, "--format=%H%x09%s"],
        capture_output=True,
        text=True,
        check=True,
    )
    rows: list[tuple[str, str]] = []
    for line in log.stdout.splitlines():
        if "\t" not in line:
            continue
        sha, _subject = line.split("\t", 1)
        body = subprocess.run(
            ["git", "log", "-1", "--format=%B", sha],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        rows.append((sha[:7], body))
    return rows or [(
        subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip(),
        subprocess.run(["git", "log", "-1", "--format=%B"], capture_output=True, text=True, check=True).stdout,
    )]


def main() -> int:
    user_name = git_config_value("user.name") or "(unset)"
    user_email = git_config_value("user.email") or "(unset)"
    hooks_path = git_config_value("core.hooksPath") or "(default .git/hooks)"
    print(f"Local git identity: user.name={user_name}, user.email={user_email}, core.hooksPath={hooks_path}")

    violations: list[str] = []
    for short_sha, body in commits_to_check():
        for line in body.splitlines():
            stripped = line.strip()
            if is_blocked_trailer(line):
                violations.append(f"{short_sha}: {stripped}")
    if violations:
        print("FAIL — AI agent trailers found in commit message(s):", file=sys.stderr)
        for item in violations:
            print(f"  - {item}", file=sys.stderr)
        print(
            "\nDo not add agent trailers (Co-authored-by, Made with, Generated with, bot Signed-off-by) on commits.",
            file=sys.stderr,
        )
        print("Fix: git commit --amend, or run scripts/strip-commit-trailers.py on .git/COMMIT_EDITMSG", file=sys.stderr)
        return 1
    print("PASS — no AI agent trailers in checked commits")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
