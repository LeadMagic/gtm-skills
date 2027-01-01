#!/usr/bin/env python3
"""Tier-2 semantic validator for deal-desk deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Core output",
    "## Frameworks Applied",
    "## Quality check",
    "## Next steps",
]

PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[one paragraph:",
    "[fill in",
    "[yyyy-mm-dd]",
    "[owner]",
    "[baseline]",
    "[target]",
    "tbd",
    "todo",
)


def section_body(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+\S", text[start:], re.M)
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
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < 600:
        errors.append(f"Deliverable too short ({len(text.strip())} < 600 chars).")

    for tok in PLACEHOLDER_TOKENS:
        if tok in lower:
            errors.append(f"Unfilled placeholder found: {tok}")

    for sec in REQUIRED_SECTIONS:
        body = section_body(text, sec)
        if not body or len(body) < 15:
            errors.append(f"Missing or empty required section: {sec}")

    core = section_body(text, "## Core output").lower()
    if core:
        if "discount" not in core and "pricing" not in core:
            errors.append("Core output must specify pricing and discount structure.")
        if "give-get" not in core and "concession" not in core:
            errors.append("Core output must specify explicit Give-Get / concession rules.")
        if not re.search(r"\$\s*[0-9,]+", core) or not re.search(r"[0-9.]+\s*%", core):
            errors.append("Core output must include concrete dollar ($) and percentage (%) margin/ROI figures.")
        if "approval" not in core and "tier" not in core:
            errors.append("Core output must specify discount approval tier / authority.")

    if errors:
        print("Deal Desk check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Deal Desk deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
