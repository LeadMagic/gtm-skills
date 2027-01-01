#!/usr/bin/env python3
"""Validate a completed content-decay-pruning deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Decay & Cannibalization Summary",
    "## GSC & GA4 Content Audit Table",
    "## 301 Redirect & Consolidation Map",
    "## Refresh Briefs & Thin-Content Remediation",
    "## 30/60/90-Day Recovery Checkpoints",
    "## Quality Check",
]

ACTION_CODES = ("refresh", "consolidate-301", "prune-410", "noindex")
DOMAIN_TERMS = [
    "gsc",
    "ga4",
    "cannibalization",
    "301",
    "410",
    "noindex",
    "sitemap",
]
MIN_CHARS = 950
PLACEHOLDER_TOKENS = (
    "[company or domain]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[/blog/url-1]",
    "[/blog/url-2]",
    "[query 1]",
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

    audit_body = section_body(text, "## GSC & GA4 Content Audit Table")
    audit_rows = count_table_data_rows(audit_body)
    if audit_rows < 4:
        errors.append(f"Audit table must include >=4 URL rows (found {audit_rows})")

    codes_used = [c for c in ACTION_CODES if c in audit_body.lower()]
    if len(codes_used) < 2:
        errors.append(
            "Audit table must apply >=2 explicit action codes (Refresh, Consolidate-301, Prune-410, Noindex)"
        )

    redirect_body = section_body(text, "## 301 Redirect & Consolidation Map")
    redirect_rows = count_table_data_rows(redirect_body)
    if redirect_rows < 2:
        errors.append(f"301 Redirect Map must include >=2 rows (found {redirect_rows})")

    checkpoints_body = section_body(text, "## 30/60/90-Day Recovery Checkpoints").lower()
    for day in ("30", "60", "90"):
        if not re.search(rf"\b{day}[\s-]*day", checkpoints_body):
            errors.append(f"Recovery Checkpoints missing {day}-day milestone")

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
        f"OK: content-decay-pruning deliverable validated ({len(text.strip())} chars, "
        f"{audit_rows} audit URLs, {redirect_rows} redirects)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
