#!/usr/bin/env python3
"""Validate a completed crm-migration-playbook deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Migration Scope & Source Baseline",
    "## Pre-Migration Dedupe & Integration Freeze Gate",
    "## Source-to-Target Object & Field Mapping",
    "## Legacy ID Crosswalk & Association Load Order",
    "## T-14 to T+7 Cutover Timeline",
    "## Post-Migration Reconciliation Checks",
    "## Rollback Triggers & Reversion Protocol",
    "## Quality Check",
]
MIN_CHARS = 1100
PLACEHOLDER_TOKENS = (
    "[company name]",
    "[source crm]",
    "[target crm]",
    "[name, role]",
    "[yyyy-mm-dd]",
    "[source_field]",
    "[target_field]",
    "[source #]",
    "[$ source]",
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

    mapping_body = section_body(text, "## Source-to-Target Object & Field Mapping")
    mapping_rows = [
        ln for ln in mapping_body.splitlines()
        if ln.strip().startswith("|") and not ln.strip().startswith("| Object") and not re.match(r"^\|[-:\s|]+\|$", ln.strip())
    ]
    if len(mapping_rows) < 4:
        errors.append("Field mapping table must include at least 4 mapped field rows")

    crosswalk_body = section_body(text, "## Legacy ID Crosswalk & Association Load Order").lower()
    if "legacy" not in crosswalk_body or "id" not in crosswalk_body:
        errors.append("Crosswalk section must specify a legacy external ID plan")

    timeline_body = section_body(text, "## T-14 to T+7 Cutover Timeline")
    if "t-14" not in timeline_body.lower() or "t+0" not in timeline_body.lower():
        errors.append("Cutover timeline must span T-14 through T+0/T+7")

    recon_body = section_body(text, "## Post-Migration Reconciliation Checks")
    if not re.search(r"(\$[\d,]+|\d+%|\d{2,})", recon_body):
        errors.append("Reconciliation checks must include numeric counts or pipeline dollar parity targets")

    rollback_body = section_body(text, "## Rollback Triggers & Reversion Protocol")
    if not re.search(r"\d+(\.\d+)?%|\d+\s*(hour|hr|min|deal)", rollback_body.lower()):
        errors.append("Rollback triggers must include at least one quantitative failure threshold")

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

    print(f"OK: crm-migration-playbook deliverable validated ({len(text.strip())} chars, {len(mapping_rows)} field mappings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
