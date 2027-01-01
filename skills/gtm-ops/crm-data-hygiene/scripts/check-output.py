#!/usr/bin/env python3
"""Validate a completed crm-data-hygiene deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Six-Dimension Data Quality Baseline",
    "## Deterministic & Fuzzy Deduplication Rules",
    "## Field-Level Survivorship Precedence Matrix",
    "## Normalization & Picklist Dictionary",
    "## Enrichment Guardrails & Merge Rollback Audit Log",
    "## Quality Check",
]

DIMENSIONS = (
    "completeness",
    "uniqueness",
    "consistency",
    "accuracy",
    "timeliness",
    "validity",
)

DOMAIN_TERMS = [
    "deterministic",
    "fuzzy",
    "survivorship",
    "normalization",
    "rollback",
    "dedupe",
    "audit",
]

MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or crm]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[xx%]",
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

    dim_body = section_body(text, "## Six-Dimension Data Quality Baseline").lower()
    missing_dims = [d for d in DIMENSIONS if d not in dim_body]
    if missing_dims:
        errors.append("Baseline scorecard missing dimensions: " + ", ".join(missing_dims))

    dedupe_body = section_body(text, "## Deterministic & Fuzzy Deduplication Rules").lower()
    if "deterministic" not in dedupe_body or "fuzzy" not in dedupe_body:
        errors.append("Deduplication section must cover both deterministic and fuzzy match rules")

    surv_body = section_body(text, "## Field-Level Survivorship Precedence Matrix")
    surv_rows = count_table_data_rows(surv_body)
    if surv_rows < 3:
        errors.append(f"Survivorship matrix must include >=3 field rows (found {surv_rows})")

    norm_body = section_body(text, "## Normalization & Picklist Dictionary")
    norm_rows = count_table_data_rows(norm_body)
    if norm_rows < 3:
        errors.append(f"Normalization dictionary must include >=3 rows (found {norm_rows})")

    rollback_body = section_body(text, "## Enrichment Guardrails & Merge Rollback Audit Log").lower()
    if "rollback" not in rollback_body or "backup" not in rollback_body:
        errors.append("Merge Rollback section must specify pre-merge backup and rollback procedure")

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
        f"OK: crm-data-hygiene deliverable validated ({len(text.strip())} chars, "
        f"{surv_rows} survivorship rules, {norm_rows} normalization rules)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
