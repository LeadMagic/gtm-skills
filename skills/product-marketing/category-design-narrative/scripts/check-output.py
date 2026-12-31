#!/usr/bin/env python3
"""Validate Category Design Narrative deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Category POV One-Pager",
    "## Old Game vs. New Game Contrast Table",
    "## Category Naming Screen Checklist",
    "## 90-Day Lightning-Strike Mobilization Calendar",
]

PLACEHOLDERS = ("[TBD]", "[TBD Category Label]", "[YYYY-MM-DD]", "[Company — Hypothetical]")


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

    if len(text.strip()) < 1000:
        errors.append("Deliverable too short (<1000 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    pov = extract_section(text, "## Category POV One-Pager")
    label_m = re.search(r"Category Label[^\n]*:\*?\*?\s*(.+)", pov, re.I)
    if not label_m:
        errors.append("Category POV One-Pager must specify a Category Label.")
    else:
        label = label_m.group(1).strip().strip("`\"'*")
        words = [w for w in re.split(r"\s+", label) if w]
        if not (2 <= len(words) <= 4):
            errors.append(f"Category Label must be 2-4 words (got {len(words)}: {label!r}).")

    if not re.search(r"example|assumption|hypothetical", pov, re.I):
        errors.append("Cost of Status Quo in Category POV must be explicitly labeled as an example or assumption.")

    table_sec = extract_section(text, "## Old Game vs. New Game Contrast Table")
    rows = [
        line for line in table_sec.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*(Shift|---)", line.strip())
    ]
    if len(rows) < 5:
        errors.append(f"Old Game vs. New Game table must have >=5 paired rows (found {len(rows)}).")

    naming = extract_section(text, "## Category Naming Screen Checklist")
    if "trademark" not in naming.lower() or "counsel" not in naming.lower():
        errors.append("Category Naming Screen Checklist must include a trademark/legal counsel clearance gate.")
    if not re.search(r"not\s+(?:constitute\s+)?legal\s+advice", naming, re.I):
        errors.append("Category Naming Screen Checklist must include a non-legal-advice note.")

    cal = extract_section(text, "## 90-Day Lightning-Strike Mobilization Calendar")
    cal_rows = [
        line for line in cal.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*(Phase|---)", line.strip())
    ]
    if len(cal_rows) < 3:
        errors.append("90-Day Lightning-Strike Calendar must include >=3 dated phase milestones.")
    for r in cal_rows:
        if not re.search(r"\b20\d{2}-\d{2}-\d{2}\b", r):
            errors.append(f"Calendar row missing YYYY-MM-DD date: {r}")
    if "pov" not in cal.lower():
        errors.append("Lightning-Strike Calendar milestones must reference the core POV asset.")

    if errors:
        print("Category Design Narrative check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Category Design Narrative passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
