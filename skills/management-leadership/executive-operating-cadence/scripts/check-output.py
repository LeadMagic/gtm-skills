#!/usr/bin/env python3
"""Validate a completed executive-operating-cadence deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## GTM Cadence Calendar",
    "## Narrative Pre-Read Memo Specification",
    "## Red / Amber Metric Exception Protocol",
    "## Decision & Action-Owner Log",
    "## Quality Check",
]
MIN_CHARS = 1100
PLACEHOLDER_TOKENS = (
    "[company name]",
    "[coo / cro / vp revops]",
    "[yyyy-mm-dd]",
    "[45 min]",
    "[90 min]",
    "[180 min]",
    "[target]",
    "[actual]",
    "[concrete decision]",
    "[single owner]",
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

    cal = section_body(text, "## GTM Cadence Calendar").lower()
    for ritual in ("wbr", "mbr", "qbr"):
        if ritual not in cal:
            errors.append(f"GTM Cadence Calendar missing {ritual.upper()} row")
    if not re.search(r"\d+\s*(min|hr|hour)", cal):
        errors.append("GTM Cadence Calendar must specify explicit timeboxes")

    memo = section_body(text, "## Narrative Pre-Read Memo Specification").lower()
    if "silent" not in memo or "decision" not in memo:
        errors.append("Narrative Pre-Read spec must include silent read window and decision prompt")

    exc = section_body(text, "## Red / Amber Metric Exception Protocol").lower()
    if "red" not in exc or "amber" not in exc or "root cause" not in exc:
        errors.append("Exception protocol must cover Red/Amber thresholds and root cause")

    dec = section_body(text, "## Decision & Action-Owner Log")
    if not all(col in dec.lower() for col in ("decision", "owner", "date", "review trigger")):
        errors.append("Decision Log must include Decision, Owner, Date, and Review Trigger columns")
    dec_rows = re.findall(r"^\|\s*DEC-\d+\b", dec, flags=re.MULTILINE)
    if len(dec_rows) < 2:
        errors.append(f"Decision Log must contain >=2 logged entries (found {len(dec_rows)})")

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

    print(f"OK: executive-operating-cadence deliverable validated ({len(text.strip())} chars, {len(dec_rows)} decision entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
