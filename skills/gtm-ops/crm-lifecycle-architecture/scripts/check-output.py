#!/usr/bin/env python3
"""Validate a completed crm-lifecycle-architecture deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Canonical Object & Relationship Schema",
    "## Revenue Lifecycle Stage Definitions & SLAs",
    "## Timestamp Hygiene & Funnel Velocity Rules",
    "## Cross-Object Field Ownership Matrix",
    "## Quality Check",
]

CORE_OBJECTS = ("account", "contact", "opportunity", "buying")
DOMAIN_TERMS = [
    "mql",
    "sql",
    "sqo",
    "sla",
    "timestamp",
    "buying committee",
    "ownership",
]

MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or organization]",
    "[owner name]",
    "[yyyy-mm-dd]",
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

    schema_body = section_body(text, "## Canonical Object & Relationship Schema")
    schema_rows = count_table_data_rows(schema_body)
    if schema_rows < 4:
        errors.append(f"Object Schema must include >=4 core objects (found {schema_rows})")
    for obj in CORE_OBJECTS:
        if obj not in schema_body.lower():
            errors.append(f"Object Schema missing core entity: {obj}")

    stage_body = section_body(text, "## Revenue Lifecycle Stage Definitions & SLAs")
    stage_rows = count_table_data_rows(stage_body)
    if stage_rows < 6:
        errors.append(f"Lifecycle Stage table must include >=6 stages (found {stage_rows})")

    ts_body = section_body(text, "## Timestamp Hygiene & Funnel Velocity Rules").lower()
    if "first" not in ts_body or ("latest" not in ts_body and "recycle" not in ts_body):
        errors.append("Timestamp Hygiene must distinguish first-entered from latest/recycled stamps")

    own_body = section_body(text, "## Cross-Object Field Ownership Matrix")
    own_rows = count_table_data_rows(own_body)
    if own_rows < 4:
        errors.append(f"Field Ownership Matrix must include >=4 field rows (found {own_rows})")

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
        f"OK: crm-lifecycle-architecture deliverable validated ({len(text.strip())} chars, "
        f"{schema_rows} objects, {stage_rows} stages, {own_rows} owned fields)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
