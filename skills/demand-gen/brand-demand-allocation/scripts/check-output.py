#!/usr/bin/env python3
"""Validate a completed brand-demand-allocation deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Growth-Stage & 95-5 Buyer-Market Diagnostic",
    "## Brand vs. Activation Budget Split & Review Horizon",
    "## Category Entry Point (CEP) Inventory",
    "## Distinctive Brand Asset Brief",
    "## Non-Last-Click Measurement Scorecard",
    "## Quality Check",
]
DOMAIN_TERMS = [
    "95-5",
    "brand",
    "activation",
    "category entry point",
    "cep",
    "horizon",
    "share of search",
]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[owner name]",
    "[fy/quarter]",
    "[$amount]",
    "[trigger 1]",
    "[trigger 10]",
    "[channel 1]",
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

    # Require >= 10 CEPs mapped in CEP Inventory
    cep_body = section_body(text, "## Category Entry Point (CEP) Inventory")
    cep_rows = re.findall(r"^\|\s*CEP-\d+\b", cep_body, flags=re.MULTILINE)
    if len(cep_rows) < 10:
        errors.append(
            f"CEP Inventory must contain >=10 mapped CEPs (CEP-01..CEP-10); found {len(cep_rows)}"
        )

    # Require explicit percentage split and review horizon
    budget_body = section_body(text, "## Brand vs. Activation Budget Split & Review Horizon")
    if "%" not in budget_body or not re.search(r"(quarter|month|year)", budget_body, re.I):
        errors.append("Budget section must state explicit % split and review horizon")

    # Require non-last-click measurement metrics
    scorecard_body = section_body(text, "## Non-Last-Click Measurement Scorecard").lower()
    if not any(k in scorecard_body for k in ("share of search", "self-reported", "unaided", "branded")):
        errors.append("Scorecard must include non-last-click mental availability metrics")

    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in lower]
    if found_placeholders:
        errors.append("Unfilled placeholders found: " + ", ".join(found_placeholders))

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,45}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)})")

    term_hits = [t for t in DOMAIN_TERMS if t in lower]
    if len(term_hits) < 4:
        errors.append(f"Missing domain context (matched {len(term_hits)}/4 required terms)")

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1

    print(
        f"OK: brand-demand-allocation deliverable validated ({len(text.strip())} chars, "
        f"{len(cep_rows)} CEPs, {len(term_hits)} domain terms)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
