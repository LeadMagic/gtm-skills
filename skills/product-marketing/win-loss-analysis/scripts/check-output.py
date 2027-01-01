#!/usr/bin/env python3
"""Validate a completed win-loss-analysis deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ['## Context', '## Framework Basis', '## Recommendation', '## Sample and Limitations', '## Decision Timeline', '## Decision Drivers and Sentiment', '## Findings and Counterexamples', '## Implementation Steps', '## Metrics', '## Risks and Open Questions', '## Quality Check']
DOMAIN_TERMS = ['win', 'loss', 'analysis', 'win loss', 'buyer research', 'competitive intelligence', 'product marketing', 'sales']
MIN_CHARS = 600
PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[one paragraph:",
    "[fill in",
    "[yyyy-mm-dd]",
    "[owner]",
    "[baseline]",
    "[target]",
    "[decision]",
    "[cohort]",
    "[finding]",
    "[artifact]",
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
        if not s or s.startswith("<!--"):
            continue
        if re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        s = re.sub(r"^\d+\.\s*$", "", s)
        if s:
            cleaned_lines.append(s)
    return len(" ".join(cleaned_lines)) >= 15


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

    missing_sections = [sec for sec in REQUIRED_SECTIONS if sec not in text]
    if missing_sections:
        errors.append("Missing required sections: " + ", ".join(missing_sections))

    empty_sections = [
        sec for sec in REQUIRED_SECTIONS
        if sec in text and not has_substantive_content(section_body(text, sec))
    ]
    if empty_sections:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty_sections))

    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in lower]
    if found_placeholders:
        errors.append("Unfilled placeholders found: " + ", ".join(found_placeholders))

    # Reject documents with leftover bracketed [placeholder] prompts (ignoring markdown checkboxes)
    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,40}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)})")

    term_hits = [term for term in DOMAIN_TERMS if term in lower]
    min_terms = min(2, len(DOMAIN_TERMS))
    if len(term_hits) < min_terms:
        errors.append(
            f"Missing domain context (matched {len(term_hits)}/{min_terms} of {DOMAIN_TERMS})"
        )

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1

    print(f"OK: win-loss-analysis deliverable validated ({len(text.strip())} chars, {len(term_hits)} domain terms)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
