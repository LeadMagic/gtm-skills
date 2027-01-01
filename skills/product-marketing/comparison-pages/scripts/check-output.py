#!/usr/bin/env python3
"""Validate a completed comparison-pages deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## SERP & Competitor Pricing Research Brief",
    "## Above-the-Fold Verdict & Honest Comparison Matrix",
    "## \"Choose Competitor When\" vs. \"Choose Us When\"",
    "## Switching & Migration Proof Block",
    "## SEO Wiring & FTC Substantiation Checklist",
    "## Quality Check",
]
MIN_CHARS = 1200
PLACEHOLDER_TOKENS = (
    "[our product]",
    "[competitor name]",
    "[name, role]",
    "[yyyy-mm-dd]",
    "[concrete price]",
    "[concrete timeline]",
    "[concrete detail]",
    "[concrete scenario 1",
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

    brief = section_body(text, "## SERP & Competitor Pricing Research Brief")
    if not re.search(r"202\d-\d{2}-\d{2}", text):
        errors.append("Deliverable must include an explicit YYYY-MM-DD pricing/claim verification date")
    if "keyword" not in brief.lower() or "pricing" not in brief.lower():
        errors.append("SERP brief must include target keywords and dated pricing")

    choose = section_body(text, "## \"Choose Competitor When\" vs. \"Choose Us When\"")
    comp_items = re.findall(r"^\s*\d+\.\s+.+", choose.split("### Choose")[1] if "### Choose" in choose else choose, flags=re.MULTILINE)
    if len(comp_items) < 2:
        errors.append("Must include >=2 explicit 'Choose Competitor When' scenarios")

    mig = section_body(text, "## Switching & Migration Proof Block").lower()
    if "migrat" not in mig and "switch" not in mig:
        errors.append("Switching & Migration Proof Block must describe migration timeline and steps")

    ftc = section_body(text, "## SEO Wiring & FTC Substantiation Checklist").lower()
    if "ftc" not in ftc or "substantiat" not in ftc:
        errors.append("FTC Substantiation Checklist must verify claim substantiation and pricing dates")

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
        f"OK: comparison-pages deliverable validated ({len(text.strip())} chars, "
        f"honest competitor criteria, migration proof, FTC checklist)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
