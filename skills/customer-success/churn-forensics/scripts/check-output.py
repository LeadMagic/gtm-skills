#!/usr/bin/env python3
"""Tier-2 semantic validator for churn-forensics deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Executive Retention Summary & Revenue Bridge",
    "## Normalized Churn Reason Pareto (Avoidable vs. Unavoidable)",
    "## Cohort Segmentation",
    "## Voluntary vs. Involuntary vs. Contraction Breakdown",
    "## Win-Back Eligibility & Structural Remediation Plan",
]

PLACEHOLDERS = (
    "[Period / Segment]",
    "[YYYY-MM-DD]",
    "[$0.00]",
    "[0.0%]",
    "[X% Avoidable",
)


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_money(section: str, label: str) -> float | None:
    m = re.search(rf"\*\*{re.escape(label)}\*\*\s*\|\s*\$?([0-9,]+(?:\.[0-9]+)?)", section, re.I)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def parse_pct(section: str, label: str) -> float | None:
    m = re.search(rf"\*\*{re.escape(label)}\*\*\s*\|\s*([0-9]+(?:\.[0-9]+)?)\s*%", section, re.I)
    if not m:
        return None
    return float(m.group(1))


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

    bridge = extract_section(text, "## Executive Retention Summary & Revenue Bridge")
    begin = parse_money(bridge, "Beginning ARR")
    exp = parse_money(bridge, "Expansion ARR")
    contr = parse_money(bridge, "Contraction ARR")
    churn = parse_money(bridge, "Churned ARR")
    end = parse_money(bridge, "Ending ARR")
    stated_grr = parse_pct(bridge, "GRR (%)")
    stated_nrr = parse_pct(bridge, "NRR (%)")

    if None in (begin, exp, contr, churn, end, stated_grr, stated_nrr):
        errors.append("Revenue Bridge must include Beginning, Expansion, Contraction, Churned, Ending ARR, GRR (%), and NRR (%).")
    elif begin <= 0:
        errors.append("Beginning ARR must be > 0.")
    else:
        expected_end = begin + exp - contr - churn
        if abs(expected_end - end) > 1.0:
            errors.append(f"Revenue bridge mismatch: expected Ending ARR {expected_end:.2f}, stated {end:.2f}.")
        expected_grr = ((begin - contr - churn) / begin) * 100.0
        expected_nrr = (end / begin) * 100.0
        if abs(expected_grr - stated_grr) > 0.2:
            errors.append(f"GRR mismatch: recomputed {expected_grr:.2f}%, stated {stated_grr:.2f}%.")
        if abs(expected_nrr - stated_nrr) > 0.2:
            errors.append(f"NRR mismatch: recomputed {expected_nrr:.2f}%, stated {stated_nrr:.2f}%.")

    pareto = extract_section(text, "## Normalized Churn Reason Pareto (Avoidable vs. Unavoidable)")
    if pareto:
        if "avoidable" not in pareto.lower() or "unavoidable" not in pareto.lower():
            errors.append("Pareto section must explicitly split Avoidable vs. Unavoidable churn.")
        non_budget_causes = ("value gap", "poor onboarding", "champion", "product gap", "bad-fit", "payment", "downsizing")
        if not any(c in pareto.lower() for c in non_budget_causes):
            errors.append("Pareto section must normalize vague 'Budget' reasons into concrete root causes.")

    if errors:
        print("Churn Forensics check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Churn Forensics deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
