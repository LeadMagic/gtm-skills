#!/usr/bin/env python3
"""Validate a completed annual-gtm-okr-planning deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Top-Level ARR & NDR Target Anchor",
    "## Company GTM Objectives & Key Results",
    "## Functional OKR Cascade",
    "## Quarterly Initiative Roadmap & Budget Guardrails",
    "## Cross-Functional Dependency Map",
    "## Explicit \"Not Doing / Stop\" List",
    "## Quality Check",
]
FUNCTIONS = ("sales", "marketing", "customer success", "product", "revops")
MIN_CHARS = 1200
PLACEHOLDER_TOKENS = (
    "[company name]",
    "[fy year]",
    "[ceo / cro name]",
    "[yyyy-mm-dd]",
    "[qualitative objective statement]",
    "[metric from baseline to target]",
    "[single named owner]",
    "[kr1 + kr2]",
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

    anchor_body = section_body(text, "## Top-Level ARR & NDR Target Anchor").lower()
    if "arr" not in anchor_body or "ndr" not in anchor_body:
        errors.append("Target anchor must specify both ARR and NDR targets")
    if not re.search(r"\$[\d,.]+|\d+%", anchor_body):
        errors.append("Target anchor must include numeric ARR/NDR values")

    okr_body = section_body(text, "## Company GTM Objectives & Key Results")
    objectives = re.findall(r"^###\s+Objective\s+\d+", okr_body, flags=re.MULTILINE)
    if not (3 <= len(objectives) <= 5):
        errors.append(f"Must define 3–5 Company Objectives (found {len(objectives)})")
    krs = re.findall(r"\*\*Owner:\*\*", okr_body)
    if len(krs) < 5:
        errors.append("Key Results must specify explicit single owners (**Owner:**)")

    cascade_body = section_body(text, "## Functional OKR Cascade").lower()
    missing_funcs = [f for f in FUNCTIONS if f not in cascade_body]
    if missing_funcs:
        errors.append("Functional OKR Cascade missing teams: " + ", ".join(missing_funcs))

    dep_body = section_body(text, "## Cross-Functional Dependency Map")
    dep_rows = re.findall(r"^\|\s*DEP-\d+\b", dep_body, flags=re.MULTILINE)
    if len(dep_rows) < 2:
        errors.append("Cross-Functional Dependency Map must have >=2 DEP-XX rows")

    stop_body = section_body(text, "## Explicit \"Not Doing / Stop\" List")
    stop_items = re.findall(r"^\s*(?:\d+\.|-)\s+\*\*?(?:STOP|DEFER)", stop_body, flags=re.MULTILINE | re.IGNORECASE)
    if len(stop_items) < 3:
        errors.append(f"Stop list must include >=3 explicit STOP/DEFER items (found {len(stop_items)})")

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
        f"OK: annual-gtm-okr-planning deliverable validated ({len(text.strip())} chars, "
        f"{len(objectives)} objectives, {len(dep_rows)} dependencies, {len(stop_items)} stop items)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
