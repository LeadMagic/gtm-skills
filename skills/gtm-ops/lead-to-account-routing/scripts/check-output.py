#!/usr/bin/env python3
"""Validate a completed lead-to-account-routing deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Routing Scope & System Stack",
    "## Lead-to-Account Matching Waterfall & Tie-Breakers",
    "## Ownership Assignment Precedence Table",
    "## OOO, Capacity Caps & SLA Escalation Timers",
    "## Routing QA Test Matrix",
    "## Quality Check",
]
MIN_CHARS = 1100
PLACEHOLDER_TOKENS = (
    "[company name]",
    "[name, role]",
    "[yyyy-mm-dd]",
    "[signal]",
    "[account]",
    "[owner]",
    "[sla]",
    "[x min]",
    "[y min",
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

    waterfall = section_body(text, "## Lead-to-Account Matching Waterfall & Tie-Breakers").lower()
    for term in ("domain", "parent", "fuzzy"):
        if term not in waterfall:
            errors.append(f"Matching waterfall missing '{term}' matching logic")

    precedence = section_body(text, "## Ownership Assignment Precedence Table").lower()
    if "round-robin" not in precedence and "round robin" not in precedence:
        errors.append("Assignment precedence table must include Round-Robin tier")

    sla_body = section_body(text, "## OOO, Capacity Caps & SLA Escalation Timers")
    if not re.search(r"\d+\s*(min|minute|hr|hour)", sla_body.lower()):
        errors.append("SLA section must include numeric timer thresholds (minutes/hours)")

    qa_body = section_body(text, "## Routing QA Test Matrix")
    qa_rows = re.findall(r"^\|\s*QA-\d+\b", qa_body, flags=re.MULTILINE)
    if len(qa_rows) < 5:
        errors.append(f"Routing QA Test Matrix must have >=5 test scenarios (found {len(qa_rows)})")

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

    print(f"OK: lead-to-account-routing deliverable validated ({len(text.strip())} chars, {len(qa_rows)} QA scenarios)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
