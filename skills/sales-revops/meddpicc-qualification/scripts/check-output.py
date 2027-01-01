#!/usr/bin/env python3
"""Validate MEDDPICC Evidence Scorecard deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Deal Context",
    "## MEDDPICC Evidence Scorecard",
    "## Stage-Exit Gate & Verdict",
    "## CRM Field Reconciliation",
    "## Action Plan & Open Risks",
]

DIMENSIONS = [
    "Metrics",
    "Economic Buyer",
    "Decision Criteria",
    "Decision Process",
    "Paper Process",
    "Identify Pain",
    "Champion",
    "Competition",
]

PLACEHOLDERS = ("[TBD]", "[Account Name]", "[Deal Name]", "[$ACV]", "[YYYY-MM-DD]", "[ADVANCE / BLOCKED]")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def find_dimension_line(scorecard: str, dim: str) -> str:
    for line in scorecard.splitlines():
        if re.search(rf"\b{re.escape(dim)}\b", line, re.I) and "|" in line:
            return line
    return ""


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
        body = extract_section(text, sec)
        if not body:
            errors.append(f"Missing or empty required section: {sec}")

    scorecard = extract_section(text, "## MEDDPICC Evidence Scorecard")
    dim_lines: dict[str, str] = {}
    for dim in DIMENSIONS:
        line = find_dimension_line(scorecard, dim)
        if not line:
            errors.append(f"MEDDPICC Scorecard missing table row for dimension: {dim}")
        else:
            dim_lines[dim] = line
            if re.search(r"\bConfirmed\b", line, re.I):
                has_citation = ('"' in line) or bool(re.search(r"\b20\d{2}-\d{2}-\d{2}\b", line))
                if not has_citation:
                    errors.append(
                        f"Dimension '{dim}' marked Confirmed without verbatim quote or dated citation."
                    )

    eb_line = dim_lines.get("Economic Buyer", "")
    ch_line = dim_lines.get("Champion", "")
    if eb_line and ch_line:
        eb_cells = [c.strip() for c in eb_line.strip("|").split("|")]
        ch_cells = [c.strip() for c in ch_line.strip("|").split("|")]
        eb_owner = eb_cells[2] if len(eb_cells) > 2 else ""
        ch_owner = ch_cells[2] if len(ch_cells) > 2 else ""
        if not eb_owner or not ch_owner or eb_owner.lower() in {"tbd", "unknown", "none"}:
            errors.append("Economic Buyer and Champion must have named contacts/roles.")
        elif eb_owner.lower() == ch_owner.lower() and "dual-hat" not in (eb_line + ch_line).lower():
            errors.append("Champion and Economic Buyer cannot be identical unless explicitly marked dual-hatted.")

    for dated_dim in ("Decision Process", "Paper Process"):
        dline = dim_lines.get(dated_dim, "")
        if dline and not re.search(r"\b20\d{2}-\d{2}-\d{2}\b", dline):
            errors.append(f"{dated_dim} must include dated milestones (YYYY-MM-DD).")

    metrics_line = dim_lines.get("Metrics", "")
    if metrics_line:
        has_bt = ("baseline" in metrics_line.lower() and "target" in metrics_line.lower())
        has_open = bool(re.search(r"\bOpen\b", metrics_line, re.I))
        if not (has_bt or has_open):
            errors.append("Metrics row must state Baseline and Target or be flagged Open.")

    verdict_sec = extract_section(text, "## Stage-Exit Gate & Verdict")
    verdict_match = re.search(r"\b(ADVANCE|BLOCKED)\b", verdict_sec)
    if not verdict_match:
        errors.append("Stage-Exit Gate & Verdict must state ADVANCE or BLOCKED.")
    elif verdict_match.group(1) == "ADVANCE":
        for gate_dim in ("Economic Buyer", "Champion", "Paper Process", "Identify Pain"):
            if not re.search(r"\bConfirmed\b", dim_lines.get(gate_dim, ""), re.I):
                errors.append(f"Verdict cannot be ADVANCE while '{gate_dim}' is not Confirmed.")

    if errors:
        print("MEDDPICC scorecard check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: MEDDPICC Evidence Scorecard passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
