#!/usr/bin/env python3
"""Validate a completed free-tool-growth deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Tool-Concept Scoring Matrix",
    "## Selected Tool Architecture & Gating / CTA Bridge",
    "## SEO & Distribution Launch Plan",
    "## Build, Maintenance & Deprecation Governance",
    "## Quality Check",
]
MIN_CHARS = 1100
PLACEHOLDER_TOKENS = (
    "[company / product name]",
    "[name, role]",
    "[icp persona",
    "[yyyy-mm-dd]",
    "[candidate 1:",
    "[tool name",
    "[eng owner]",
    "[gtm owner]",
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

    matrix = section_body(text, "## Tool-Concept Scoring Matrix")
    cand_rows = [
        ln for ln in matrix.splitlines()
        if ln.strip().startswith("|") and not ln.strip().startswith("| Candidate") and not re.match(r"^\|[-:\s|]+\|$", ln.strip())
    ]
    if len(cand_rows) < 3:
        errors.append(f"Scoring matrix must evaluate >=3 candidate tools (found {len(cand_rows)})")

    bridge = section_body(text, "## Selected Tool Architecture & Gating / CTA Bridge").lower()
    if "ungated" not in bridge or "cta" not in bridge:
        errors.append("Gating / CTA Bridge section must specify ungated access and CTA bridge")

    seo = section_body(text, "## SEO & Distribution Launch Plan").lower()
    if "keyword" not in seo or "schema" not in seo:
        errors.append("SEO & Distribution plan must include target keywords and schema/on-page plan")

    gov = section_body(text, "## Build, Maintenance & Deprecation Governance").lower()
    if "owner" not in gov or ("$" not in gov and "cost" not in gov) or "deprecat" not in gov:
        errors.append("Governance table must include owners, cost limits, and deprecation triggers")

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
        f"OK: free-tool-growth deliverable validated ({len(text.strip())} chars, "
        f"{len(cand_rows)} scored tool concepts)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
