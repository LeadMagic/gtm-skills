#!/usr/bin/env python3
"""Tier-2 semantic validator for proposal-and-rfp-response deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Discovery-Readiness Gate",
    "## Champion-Forwardable Executive Summary",
    "## SOW Scope, Non-Goals & Acceptance Criteria",
    "## Commercial Line Items & Reconciled TCV",
    "## Requirement Compliance Matrix",
]

PLACEHOLDERS = (
    "[Account Name]",
    "[YYYY-MM-DD]",
    "[Verified metric",
    "[Non-Goal 1",
    "[Enterprise Platform License]",
    "[10800.00]",
    "[13300.00]",
)


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_money(val: str) -> float | None:
    cleaned = re.sub(r"[$,*\s]", "", val)
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def parse_pct(val: str) -> float | None:
    cleaned = re.sub(r"[%,*\s]", "", val)
    if not cleaned:
        return None
    try:
        return float(cleaned)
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

    if len(text.strip()) < 700:
        errors.append("Deliverable too short (<700 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    gate = extract_section(text, "## Discovery-Readiness Gate")
    if not gate:
        errors.append("Missing or empty required section: ## Discovery-Readiness Gate")
    is_blocked = "discovery gap list" in gate.lower() or "blocked" in gate.lower()

    if not is_blocked:
        for sec in REQUIRED_SECTIONS:
            if not extract_section(text, sec):
                errors.append(f"Missing or empty required section: {sec}")

        sow = extract_section(text, "## SOW Scope, Non-Goals & Acceptance Criteria")
        if sow:
            if "non-goal" not in sow.lower() and "out of scope" not in sow.lower():
                errors.append("SOW section must include explicit Non-Goals / Out of Scope items.")
            if "acceptance criteria" not in sow.lower():
                errors.append("SOW section must include explicit Acceptance Criteria.")

        comm = extract_section(text, "## Commercial Line Items & Reconciled TCV")
        if comm:
            rows = []
            for line in comm.splitlines():
                s = line.strip()
                if not s.startswith("|"):
                    continue
                cells = [c.strip() for c in s.strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c or "---") for c in cells):
                    continue
                rows.append(cells)

            if len(rows) < 3:
                errors.append("Commercial table must include header, at least 1 line item, and Total TCV row.")
            else:
                data_rows = rows[1:]
                stated_tcv = None
                computed_tcv = 0.0
                for r in data_rows:
                    if len(r) < 6:
                        continue
                    if "total tcv" in r[0].lower() or "total contract" in r[0].lower():
                        stated_tcv = parse_money(r[5])
                        continue
                    qty = parse_money(r[1])
                    unit = parse_money(r[2])
                    disc = parse_pct(r[3])
                    term = parse_money(r[4])
                    line_total = parse_money(r[5])
                    if None in (qty, unit, disc, term, line_total):
                        errors.append(f"Commercial row '{r[0]}' has non-numeric pricing fields.")
                        continue
                    expected = round(qty * unit * (1.0 - disc / 100.0) * (term / 12.0), 2)
                    if abs(expected - line_total) > 0.05:
                        errors.append(
                            f"Commercial row '{r[0]}' math mismatch: expected {expected:.2f}, stated {line_total:.2f}."
                        )
                    computed_tcv = round(computed_tcv + expected, 2)

                if stated_tcv is None:
                    errors.append("Commercial table missing Total TCV row.")
                elif abs(computed_tcv - stated_tcv) > 0.05:
                    errors.append(f"Total TCV mismatch: sum of line items={computed_tcv:.2f}, stated={stated_tcv:.2f}.")

    if errors:
        print("Proposal & RFP Response check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Proposal & RFP Response deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
