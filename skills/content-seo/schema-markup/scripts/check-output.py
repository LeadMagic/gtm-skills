#!/usr/bin/env python3
"""Validate a completed schema-markup deliverable."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Page-Type to Schema Eligibility Matrix",
    "## Entity @id Linking Architecture",
    "## JSON-LD Implementation Blocks",
    "## Deprecation & Eligibility Guardrails",
    "## Rich Results & Schema.org Validation Checklist",
    "## Quality Check",
]

DOMAIN_TERMS = [
    "json-ld",
    "@context",
    "@type",
    "@id",
    "schema.org",
    "howto",
    "faq",
]

MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or domain]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[brand name]",
    "[product name]",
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


def extract_json_blocks(text: str) -> list[str]:
    return re.findall(r"```(?:json|json-ld|jsonld)?\s*\n(\{[\s\S]*?\})\s*\n```", text, flags=re.IGNORECASE)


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

    matrix_body = section_body(text, "## Page-Type to Schema Eligibility Matrix")
    matrix_rows = count_table_data_rows(matrix_body)
    if matrix_rows < 4:
        errors.append(f"Eligibility matrix must include >=4 page-type rows (found {matrix_rows})")

    json_blocks = extract_json_blocks(text)
    if len(json_blocks) < 2:
        errors.append(f"Must include >=2 JSON-LD code blocks (found {len(json_blocks)})")
    else:
        valid_blocks = 0
        for idx, raw in enumerate(json_blocks, 1):
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"JSON-LD block #{idx} failed to parse: {exc}")
                continue
            dumped = json.dumps(parsed)
            if "@context" not in dumped or "@type" not in dumped or "@id" not in dumped:
                errors.append(f"JSON-LD block #{idx} must include @context, @type, and @id")
            else:
                valid_blocks += 1
        if valid_blocks < 2 and not errors:
            errors.append("Need >=2 valid JSON-LD blocks with @context, @type, and @id")

    guardrails_body = section_body(text, "## Deprecation & Eligibility Guardrails").lower()
    if "howto" not in guardrails_body:
        errors.append("Deprecation guardrails must address HowTo rich-result deprecation")
    if "faq" not in guardrails_body:
        errors.append("Deprecation guardrails must address FAQPage gov/health restriction")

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
        f"OK: schema-markup deliverable validated ({len(text.strip())} chars, "
        f"{matrix_rows} templates, {len(json_blocks)} JSON-LD blocks)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
