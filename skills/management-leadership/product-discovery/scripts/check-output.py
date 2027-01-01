#!/usr/bin/env python3
"""Validate a completed product-discovery deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Measurable Product Outcome & Guardrail Tree",
    "## Opportunity Solution Tree",
    "## 4-Risk Assumption Map & Numeric Test Cards",
    "## Weekly Continuous Discovery Cadence & LNO Triage",
    "## Discovery-to-Delivery Handoff Brief",
    "## Quality Check",
]
CAGAN_RISKS = ["value", "usability", "feasibility", "viability"]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[product or initiative name]",
    "[names]",
    "[yyyy-mm-dd]",
    "[metric name, baseline -> target",
    "[customer pain/need",
    "[pass >= x",
    "[pass <= x",
    "tbd",
    "todo",
)


def section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip().startswith(heading):
            start = idx + 1
            break
    if start is None:
        return ""
    body_lines: list[str] = []
    in_code = False
    for line in lines[start:]:
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^#{1,2}\s+\S", line):
            break
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def has_substantive_content(body: str) -> bool:
    cleaned: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        if s:
            cleaned.append(s)
    return len(" ".join(cleaned)) >= 20


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else None
    if not path or not path.is_file():
        print("Usage: check-output.py path/to/deliverable.md")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < MIN_CHARS:
        errors.append(f"Deliverable too short ({len(text.strip())} < {MIN_CHARS} chars)")

    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        errors.append("Missing required sections: " + ", ".join(missing))

    empty = [
        s
        for s in REQUIRED_SECTIONS
        if s in text and not has_substantive_content(section_body(text, s))
    ]
    if empty:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty))

    ost_body = section_body(text, "## Opportunity Solution Tree")
    opp_count = len(re.findall(r"\bOpportunity\s+\d+\b", ost_body))
    sol_count = len(re.findall(r"\bSolution\s+[A-Z0-9]+\b", ost_body))
    if opp_count < 3:
        errors.append(f"OST must include >=3 customer opportunities (found {opp_count})")
    if sol_count < 2:
        errors.append(f"OST must include >=2 candidate solutions (found {sol_count})")

    risk_body = section_body(text, "## 4-Risk Assumption Map & Numeric Test Cards").lower()
    missing_risks = [r for r in CAGAN_RISKS if r not in risk_body]
    if missing_risks:
        errors.append("Missing Cagan risk categories: " + ", ".join(missing_risks))
    if not re.search(r"(>=|<=|>|<|\d+%|\d+/\d+|\d+\s*(ms|days?|hours?|users?))", risk_body):
        errors.append("4-Risk test cards must include numeric pass/fail thresholds")

    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in lower]
    if found_placeholders:
        errors.append("Unfilled placeholders found: " + ", ".join(found_placeholders))

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,45}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)})")

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1

    print(
        f"OK: product-discovery deliverable validated ({len(text.strip())} chars, "
        f"{opp_count} opportunities, {sol_count} solutions, 4 Cagan risks)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
