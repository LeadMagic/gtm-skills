#!/usr/bin/env python3
"""Tier-2 semantic validator for cold-email-copywriting deliverables."""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Core Output",
    "## Frameworks Applied",
    "## Quality Check",
    "## Next Steps",
]

PLACEHOLDERS = (
    "[Company or product name]",
    "[Primary ICP, segment, or cohort]",
    "[Deliverable owner]",
    "[YYYY-MM-DD]",
    "[subject line]",
    "[Email body]",
    "[First name]",
    "[Immediate action",
)


def load_linter():
    linter_path = Path(__file__).resolve().parent / "cold-email-lint.py"
    spec = importlib.util.spec_from_file_location("cold_email_lint", linter_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-output.py <path/to/deliverable.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []

    if len(text.strip()) < 600:
        errors.append("Deliverable too short (<600 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    core = extract_section(text, "## Core Output")
    if core:
        if "subject:" not in core.lower():
            errors.append("Core Output must contain at least one email Subject line.")
        linter = load_linter()
        lint_res = linter.lint_text(core)
        errors.extend(lint_res["rules_failed"])

    if errors:
        print("Cold Email Copywriting check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Cold Email Copywriting deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
