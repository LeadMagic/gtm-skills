#!/usr/bin/env python3
"""Validate a completed reverse-etl-activation deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Warehouse Source Models & Activation Signals",
    "## Source-to-CRM Object & Field Mapping Table",
    "## Sync Key, Upsert & Dedupe Safety Rules",
    "## Sync Cadence, Trigger & Rate-Limit Governance",
    "## Failure Alerting & Dead-Letter Runbook",
    "## Quality Check",
]

DOMAIN_TERMS = [
    "warehouse",
    "upsert",
    "dedupe",
    "rate",
    "dead-letter",
    "sync key",
    "cadence",
]

MIN_CHARS = 950
PLACEHOLDER_TOKENS = (
    "[company or pipeline name]",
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

    map_body = section_body(text, "## Source-to-CRM Object & Field Mapping Table")
    map_rows = count_table_data_rows(map_body)
    if map_rows < 4:
        errors.append(f"Field Mapping Table must include >=4 rows (found {map_rows})")

    key_body = section_body(text, "## Sync Key, Upsert & Dedupe Safety Rules").lower()
    if "key" not in key_body or ("upsert" not in key_body and "update-only" not in key_body):
        errors.append("Sync Key section must specify primary key and upsert/update-only mode")

    cadence_body = section_body(text, "## Sync Cadence, Trigger & Rate-Limit Governance").lower()
    if "rate" not in cadence_body and "backoff" not in cadence_body and "429" not in cadence_body:
        errors.append("Cadence & Rate-Limit section must specify rate-limit or backoff controls")

    dlq_body = section_body(text, "## Failure Alerting & Dead-Letter Runbook").lower()
    if "alert" not in dlq_body or ("dead-letter" not in dlq_body and "replay" not in dlq_body):
        errors.append("Failure Runbook must specify alerting and dead-letter/replay steps")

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
        f"OK: reverse-etl-activation deliverable validated ({len(text.strip())} chars, "
        f"{map_rows} mapped fields)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
