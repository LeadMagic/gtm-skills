#!/usr/bin/env python3
"""Tier-2 semantic validator for icp-scoring deliverables."""
from __future__ import annotations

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
    "[Company Name]",
    "[Complete attribute table",
    "[Role/Title]",
    "[Immediate action",
)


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

    if len(text.strip()) < 700:
        errors.append("Deliverable too short (<700 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    core = extract_section(text, "## Core Output")
    if core:
        # Check Scorecard Summary weights sum to 100%
        weights: list[float] = []
        for dim in ("Firmographic", "Technographic", "Behavioral", "Intent"):
            m = re.search(rf"\|\s*{dim}\s*\|\s*([0-9]+(?:\.[0-9]+)?)\s*%", core, re.I)
            if not m:
                errors.append(f"Scorecard Summary missing weight % row for dimension: {dim}")
            else:
                weights.append(float(m.group(1)))

        if len(weights) == 4:
            total_w = sum(weights)
            if abs(total_w - 100.0) > 0.1:
                errors.append(f"ICP dimension weights sum to {total_w:.1f}%, expected 100.0%.")

        if "negative persona" not in core.lower() and "disqualif" not in core.lower() and "override" not in core.lower():
            errors.append("Core Output must define Negative Persona / hard disqualifier override rules.")

        if "buying committee" not in core.lower() or "economic buyer" not in core.lower():
            errors.append("Core Output must include a Buying Committee Map with Economic Buyer.")

    if errors:
        print("ICP Scoring check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: ICP Scoring deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
