#!/usr/bin/env python3
"""Validate a completed cohort-retention-analysis deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Cohort Definition Specification",
    "## Warehouse-Native SQL Query",
    "## Cohort Retention Matrix",
    "## Segment Comparison Table",
    "## Curve-Flattening Diagnosis & Actions",
    "## Quality Check",
]

DOMAIN_TERMS = [
    "cohort",
    "logo",
    "nrr",
    "grr",
    "retention",
    "mrr",
    "flatten",
]

MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or product]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[2025-01]",
    "[xx% / xx%]",
    "[insert ",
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
    level = heading.count("#", 0, 4)
    pattern = rf"^#{{1,{level}}}\s+\S"
    body_lines: list[str] = []
    in_code = False
    for line in lines[start:]:
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(pattern, line):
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


def count_table_data_rows(body: str) -> int:
    rows = 0
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        if re.match(r"^\|[-:\s|]+\|$", s):
            continue
        rows += 1
    return max(0, rows - 1)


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

    sql_body = section_body(text, "## Warehouse-Native SQL Query")
    sql_blocks = re.findall(r"```(?:sql)?\s*\n([\s\S]*?)\n```", sql_body, flags=re.IGNORECASE)
    if not sql_blocks:
        errors.append("Missing fenced SQL query block in Warehouse-Native SQL Query section")
    else:
        sql_upper = sql_blocks[0].upper()
        for kw in ("SELECT", "FROM", "GROUP BY"):
            if kw not in sql_upper:
                errors.append(f"SQL query block missing required clause: {kw}")

    matrix_body = section_body(text, "## Cohort Retention Matrix")
    matrix_rows = count_table_data_rows(matrix_body)
    if matrix_rows < 3:
        errors.append(f"Cohort Retention Matrix must include >=3 cohort rows (found {matrix_rows})")

    seg_body = section_body(text, "## Segment Comparison Table")
    seg_rows = count_table_data_rows(seg_body)
    if seg_rows < 2:
        errors.append(f"Segment Comparison Table must include >=2 segment rows (found {seg_rows})")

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
        f"OK: cohort-retention-analysis deliverable validated ({len(text.strip())} chars, "
        f"{matrix_rows} cohorts, {seg_rows} segments)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
