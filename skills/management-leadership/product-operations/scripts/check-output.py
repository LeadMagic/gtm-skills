#!/usr/bin/env python3
"""Validate a completed product-operations deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## 3-Pillar Product Ops Charter & Maturity Scorecard",
    "## Product Process AOR Matrix",
    "## Outcome-Based Roadmap & Product Kata Review",
    "## Bi-Weekly Product Review Pre-Read & Decision Register",
    "## Quality Check",
]
THREE_PILLARS = [
    "data & insights",
    "customer & market research",
    "process & governance",
]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or product org]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[primary]",
    "[backup]",
    "[sop link/doc]",
    "[initiative 1]",
    "[metric target]",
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
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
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
        s
        for s in REQUIRED_SECTIONS
        if s in text and not has_substantive_content(section_body(text, s))
    ]
    if empty:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty))

    charter_body = section_body(
        text, "## 3-Pillar Product Ops Charter & Maturity Scorecard"
    ).lower()
    missing_pillars = [p for p in THREE_PILLARS if p not in charter_body]
    if missing_pillars:
        errors.append("Charter missing Product Ops pillars: " + ", ".join(missing_pillars))
    if "owner" not in charter_body or "cadence" not in charter_body:
        errors.append("Charter must specify owner and cadence for pillars")

    aor_body = section_body(text, "## Product Process AOR Matrix").lower()
    if not all(k in aor_body for k in ("primary", "backup", "sop")):
        errors.append("AOR Matrix must include Primary DRI, Backup DRI, and SOP columns")

    dec_body = section_body(text, "## Bi-Weekly Product Review Pre-Read & Decision Register")
    dec_rows = re.findall(r"^\|\s*DEC-\d+\b", dec_body, flags=re.MULTILINE)
    if len(dec_rows) < 1:
        errors.append("Decision Register must contain at least 1 logged decision (DEC-001+)")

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
        f"OK: product-operations deliverable validated ({len(text.strip())} chars, "
        f"3 pillars, AOR matrix, {len(dec_rows)} decision register entries)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
