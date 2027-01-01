#!/usr/bin/env python3
"""Validate a completed signup-flow-cro deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Funnel Drop-Off Audit",
    "## Form Field Keep / Cut / Defer Table",
    "## Auth & Card-Upfront Decision Matrix",
    "## Mobile & Error-State UX Fixes",
    "## ICE-Scored A/B Experiment Backlog",
    "## Quality Check",
]
MIN_CHARS = 1100
PLACEHOLDER_TOKENS = (
    "[product / company name]",
    "[name, role]",
    "[x.x%]",
    "[y.y%]",
    "[yyyy-mm-dd]",
    "[volume]",
    "[hypothesis]",
    "[if we..., then... because...]",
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

    funnel = section_body(text, "## Funnel Drop-Off Audit")
    if not re.search(r"\d+(\.\d+)?%", funnel):
        errors.append("Funnel Drop-Off Audit must include numeric conversion/drop-off percentages")

    fields = section_body(text, "## Form Field Keep / Cut / Defer Table").lower()
    for decision in ("keep", "cut", "defer"):
        if decision not in fields:
            errors.append(f"Form Field table must use Keep / Cut / Defer decisions (missing '{decision}')")

    auth = section_body(text, "## Auth & Card-Upfront Decision Matrix").lower()
    if "sso" not in auth or "card" not in auth:
        errors.append("Auth & Card-Upfront section must cover SSO and card-upfront/cardless decision")

    exp = section_body(text, "## ICE-Scored A/B Experiment Backlog")
    exp_rows = re.findall(r"^\|\s*EXP-\d+\b", exp, flags=re.MULTILINE)
    if len(exp_rows) < 3:
        errors.append(f"Experiment backlog must include >=3 EXP-XX rows (found {len(exp_rows)})")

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

    print(f"OK: signup-flow-cro deliverable validated ({len(text.strip())} chars, {len(exp_rows)} ICE experiments)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
