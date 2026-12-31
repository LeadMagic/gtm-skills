#!/usr/bin/env python3
"""Validate Solutions Engineering POV Charter deliverables."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Charter Header",
    "## Scope & Explicit Non-Goals",
    "## Success Criteria (Pass/Fail)",
    "## Weighted Decision-Criteria Matrix",
    "## Environment & Data-Isolation Plan",
    "## Evaluation Timeline & Technical-Win Gate",
    "## Executive Readout Outline",
]

PLACEHOLDERS = ("[TBD]", "[TBD%]", "[Account Name]", "[YYYY-MM-DD]", "[Opportunity Name]")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def find_date_field(header: str, label: str) -> date | None:
    m = re.search(rf"{re.escape(label)}[^\n]*(20\d{{2}}-\d{{2}}-\d{{2}})", header, re.I)
    if not m:
        return None
    try:
        return date.fromisoformat(m.group(1))
    except ValueError:
        return None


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

    header = extract_section(text, "## Charter Header")
    start_d = find_date_field(header, "POV Start Date")
    end_d = find_date_field(header, "POV End Date")
    dec_d = find_date_field(header, "Decision Meeting Date")
    if not start_d or not end_d or not dec_d:
        errors.append("Charter Header must include POV Start Date, POV End Date, and Decision Meeting Date (YYYY-MM-DD).")
    else:
        if start_d >= end_d:
            errors.append(f"POV Start Date ({start_d}) must be before POV End Date ({end_d}).")
        if dec_d > end_d or dec_d < start_d:
            errors.append(f"Decision Meeting Date ({dec_d}) must fall between Start ({start_d}) and End ({end_d}).")

    for owner_label in ("Buyer Technical Owner", "Seller SE Owner"):
        m = re.search(rf"{re.escape(owner_label)}\s*:\*?\*?\s*(.+)", header, re.I)
        val = m.group(1).strip() if m else ""
        if not val or re.search(r"\b(tbd|unknown|none)\b", val, re.I):
            errors.append(f"Charter Header must name a non-TBD {owner_label}.")

    scope_sec = extract_section(text, "## Scope & Explicit Non-Goals")
    if "non-goal" not in scope_sec.lower():
        errors.append("Scope & Explicit Non-Goals must explicitly list Non-Goals.")

    sc_sec = extract_section(text, "## Success Criteria (Pass/Fail)")
    sc_rows = [
        line for line in sc_sec.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*(ID|---)", line.strip())
    ]
    if not sc_rows:
        errors.append("Success Criteria table must contain at least one criterion row.")
    for row in sc_rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 6 or any(not c or c.lower() == "tbd" for c in cells[:6]):
            errors.append(f"Success Criterion row incomplete (needs ID, Criterion, Baseline, Target, Method, Pass/Fail): {row}")

    matrix_sec = extract_section(text, "## Weighted Decision-Criteria Matrix")
    m_rows = [
        line for line in matrix_sec.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*(Decision|---)", line.strip())
    ]
    if not m_rows:
        errors.append("Weighted Decision-Criteria Matrix must contain at least one criterion row.")
    for row in m_rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 4:
            errors.append(f"Malformed Decision-Criteria row: {row}")
            continue
        tc_cell = cells[2]
        if not re.search(r"\bTC\d+\b", tc_cell, re.I):
            errors.append(f"Decision Criterion '{cells[0]}' must map to at least one Test Case ID (e.g., TC1).")

    if errors:
        print("POV Charter check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: POV Charter passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
