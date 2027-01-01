#!/usr/bin/env python3
"""Tier-2 semantic validator for roi-calculator deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Core output",
    "## Frameworks Applied",
    "## Quality check",
    "## Next steps",
]
DOMAIN_TERMS = ["roi", "payback", "npv", "conservative", "value", "meddic"]
MIN_CHARS = 700
PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[prospect name]",
    "[champion name]",
    "[economic buyer name]",
    "[one paragraph:",
    "[driver 1]",
    "[assumption 1]",
    "[specific source]",
    "[field]",
    "[value]",
    "[insert ",
    "tbd",
    "todo",
)


def section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip() == heading:
            start = idx + 1
            break
    if start is None:
        return ""
    body_lines: list[str] = []
    in_code = False
    for line in lines[start:]:
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^##\s+\S", line):
            break
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def has_substantive_content(body: str) -> bool:
    cleaned_lines: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$\",", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        s = re.sub(r"^\d+\.\s*$", "", s)
        if s:
            cleaned_lines.append(s)
    return len(" ".join(cleaned_lines)) >= 20


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else None
    if not path or not path.is_file():
        print("Usage: check-output.py path/to/deliverable.md", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < MIN_CHARS:
        errors.append(f"Deliverable too short ({len(text.strip())} < {MIN_CHARS} chars)")

    missing_sections = [sec for sec in REQUIRED_SECTIONS if sec not in text]
    if missing_sections:
        errors.append("Missing required sections: " + ", ".join(missing_sections))

    empty_sections = [
        sec for sec in REQUIRED_SECTIONS
        if sec in text and not has_substantive_content(section_body(text, sec))
    ]
    if empty_sections:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty_sections))

    core = section_body(text, "## Core output").lower()
    has_conservative = "conservative" in core or "worst" in core
    has_base = "moderate" in core or "base" in core
    has_upside = "aggressive" in core or "best" in core or "upside" in core
    if not (has_conservative and has_base and has_upside):
        errors.append(
            "Core output must present a 3-scenario sensitivity range (Conservative/Worst, Moderate/Base, and Aggressive/Best)."
        )
    if "payback" not in core:
        errors.append("Core output must include Payback Period.")
    if "roi" not in core:
        errors.append("Core output must include 3-Year ROI.")
    if "source:" not in core and "gold" not in core and "silver" not in core:
        errors.append("Core output must document assumption sources/evidence tiers.")

    if re.search(r"\$X\b|\bX%|\bX\.X mo\b", text):
        errors.append("Unfilled template metric placeholder ($X / X% / X.X mo) found.")

    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in lower]
    if found_placeholders:
        errors.append("Unfilled placeholders found: " + ", ".join(found_placeholders))

    stripped_checks = re.sub(r"\[[ xX]\\]", "", text)
    stripped_checks = re.sub(r"\[[ xX]\]", "", stripped_checks)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,40}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)})")

    term_hits = [term for term in DOMAIN_TERMS if term in lower]
    if len(term_hits) < 3:
        errors.append(f"Missing domain context (matched {len(term_hits)}/3 of {DOMAIN_TERMS})")

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1

    print(f"OK: roi-calculator deliverable validated ({len(text.strip())} chars, 3-scenario sensitivity)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
