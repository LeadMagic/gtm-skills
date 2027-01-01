#!/usr/bin/env python3
"""Tier-2 semantic validator for behavioral-lead-scoring deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Noise Filtering Policy",
    "## Behavioral Event Taxonomy & Half-Life Decay",
    "## Negative & Disqualifying Rules",
    "## 2D Fit x Behavior Routing Matrix",
    "## Backtest Calibration & Nurture Recycle Rules",
]

PLACEHOLDERS = (
    "[Workspace / Segment]",
    "[YYYY-MM-DD]",
    "[0 points]",
    "[Hand-raiser form submission]",
    "[Trailing 90 days",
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

    if len(text.strip()) < 650:
        errors.append("Deliverable too short (<650 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    noise = extract_section(text, "## Noise Filtering Policy")
    if noise:
        if "mpp" not in noise.lower() and "email open" not in noise.lower():
            errors.append("Noise Filtering Policy must address Apple MPP / email open filtering.")
        if "bot" not in noise.lower() and "scanner" not in noise.lower():
            errors.append("Noise Filtering Policy must address bot/security-scanner click filtering.")

    tax = extract_section(text, "## Behavioral Event Taxonomy & Half-Life Decay")
    if tax:
        if "0.5^" not in tax and "0.5 **" not in tax:
            errors.append("Taxonomy section must specify exponential half-life decay formula (0.5^).")
        if "|" not in tax:
            errors.append("Taxonomy section must contain an event decay table.")

    neg = extract_section(text, "## Negative & Disqualifying Rules")
    if neg and ("-" not in neg or "|" not in neg):
        errors.append("Negative & Disqualifying Rules must include negative point/disqualifying table rows.")

    matrix = extract_section(text, "## 2D Fit x Behavior Routing Matrix")
    if matrix:
        for bucket in ("MQL-FastTrack", "MQL-Standard", "Nurture", "Disqualified"):
            if bucket not in matrix:
                errors.append(f"2D Routing Matrix missing bucket: {bucket}")

    if errors:
        print("Behavioral Lead Scoring check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Behavioral Lead Scoring deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
