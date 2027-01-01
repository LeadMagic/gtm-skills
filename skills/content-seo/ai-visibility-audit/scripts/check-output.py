#!/usr/bin/env python3
"""Validate a completed ai-visibility-audit deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Executive Baseline & Share-of-Model",
    "## Buyer Prompt Panel",
    "## Citation vs. Recommendation Gap",
    "## AI Crawler & llms.txt Readiness",
    "## Hallucination & Source-Correction Map",
    "## Quality Check",
]

AI_ENGINES = [
    "chatgpt",
    "perplexity",
    "ai overview",
    "google ai",
    "gemini",
    "claude",
]

DOMAIN_TERMS = [
    "share-of-model",
    "citation",
    "recommendation",
    "llms.txt",
    "robots.txt",
    "hallucination",
    "crawler",
]

MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or brand name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[prompt 1]",
    "[result]",
    "[status]",
    "[retrieved url]",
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

    panel_body = section_body(text, "## Buyer Prompt Panel")
    prompt_rows = count_table_data_rows(panel_body)
    if prompt_rows < 10:
        errors.append(f"Buyer Prompt Panel must include >=10 prompts (found {prompt_rows})")

    engines_hit = [e for e in AI_ENGINES if e in lower]
    if len(engines_hit) < 3:
        errors.append(f"Must cover >=3 AI engines (found {len(engines_hit)})")

    baseline_body = section_body(text, "## Executive Baseline & Share-of-Model")
    if not re.search(r"\d+(?:\.\d+)?%", baseline_body):
        errors.append("Executive Baseline must include numeric percentage Share-of-Model metrics")

    crawler_body = section_body(text, "## AI Crawler & llms.txt Readiness")
    crawler_rows = count_table_data_rows(crawler_body)
    if crawler_rows < 4:
        errors.append(f"AI Crawler table must include >=4 rows (found {crawler_rows})")

    correction_body = section_body(text, "## Hallucination & Source-Correction Map")
    correction_rows = count_table_data_rows(correction_body)
    if correction_rows < 2:
        errors.append(
            f"Hallucination & Source-Correction Map must include >=2 action rows (found {correction_rows})"
        )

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
        f"OK: ai-visibility-audit deliverable validated ({len(text.strip())} chars, "
        f"{prompt_rows} prompts, {len(engines_hit)} engines, {crawler_rows} crawler checks)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
