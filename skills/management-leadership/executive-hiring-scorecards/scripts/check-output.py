#!/usr/bin/env python3
"""Validate a completed executive-hiring-scorecards deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Role Mission",
    "## Measurable 12-Month Outcomes",
    "## Weighted Competency Rubric",
    "## Non-Redundant Interview Loop & Bar-Raiser Calibration",
    "## Topgrading / TORC Reference Triangulation Script",
    "## Quality Check",
]
MIN_CHARS = 1200
PLACEHOLDER_TOKENS = (
    "[role title",
    "[company name",
    "[ceo / cro name]",
    "[yyyy-mm]",
    "[metric / deliverable]",
    "[competency 1]",
    "[anchor 1]",
    "[anchor 3]",
    "[anchor 5]",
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
        s for s in REQUIRED_SECTIONS if s in text and not has_substantive_content(section_body(text, s))
    ]
    if empty:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty))

    if "legal advice" not in lower and "compliance" not in lower:
        errors.append("Deliverable must include brief HR/legal compliance disclaimer")

    outcomes = section_body(text, "## Measurable 12-Month Outcomes")
    outcome_lines = re.findall(r"^\s*\d+\.\s+.+", outcomes, flags=re.MULTILINE)
    if len(outcome_lines) < 5:
        errors.append(f"Must include >=5 numbered 12-month outcomes (found {len(outcome_lines)})")
    if not re.search(r"(\d+%|\$[\d,.]+|\d+\s*(mo|month|quarter|q[1-4]|day))", outcomes.lower()):
        errors.append("Outcomes must contain numeric targets and timelines")

    rubric = section_body(text, "## Weighted Competency Rubric")
    weights = [int(w) for w in re.findall(r"\|\s*(\d{1,3})%?\s*\|", rubric)]
    if not weights or sum(weights) != 100:
        errors.append(f"Competency rubric weights must sum to 100% (found {weights}, sum={sum(weights)})")

    loop = section_body(text, "## Non-Redundant Interview Loop & Bar-Raiser Calibration")
    loop_rows = [
        ln for ln in loop.splitlines()
        if ln.strip().startswith("|") and not ln.strip().startswith("| Stage") and not re.match(r"^\|[-:\s|]+\|$", ln.strip())
    ]
    if len(loop_rows) < 4:
        errors.append(f"Interview loop matrix must include >=4 distinct interviewer rows (found {len(loop_rows)})")

    ref = section_body(text, "## Topgrading / TORC Reference Triangulation Script").lower()
    if "torc" not in ref or ("manager" not in ref and "boss" not in ref):
        errors.append("Reference script must include TORC framing and former manager/boss triangulation")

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
        f"OK: executive-hiring-scorecards deliverable validated ({len(text.strip())} chars, "
        f"{len(outcome_lines)} outcomes, {len(loop_rows)} interview stages)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
