#!/usr/bin/env python3
"""Validate a completed cancel-save-dunning deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Cancel-Flow Exit Survey & Reason Taxonomy",
    "## Dynamic Save-Offer Routing Table",
    "## Pause, Downgrade & Ethical Compliance Guardrails",
    "## Failed-Payment Dunning & Smart-Retry Schedule",
    "## Recovery KPIs & Experimentation Targets",
    "## Quality Check",
]
MIN_CHARS = 1200
PLACEHOLDER_TOKENS = (
    "[company / product name]",
    "[name, role]",
    "[yyyy-mm-dd]",
    "[time-boxed discount",
    "[1–3 month account pause]",
    "[downgrade to starter",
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

    routing = section_body(text, "## Dynamic Save-Offer Routing Table").lower()
    for term in ("pause", "downgrade", "discount"):
        if term not in routing:
            errors.append(f"Save-Offer Routing Table missing '{term}' offer path")
    routing_rows = [
        ln for ln in routing.splitlines()
        if ln.strip().startswith("|") and not ln.strip().startswith("| exit reason") and not re.match(r"^\|[-:\s|]+\|$", ln.strip())
    ]
    if len(routing_rows) < 4:
        errors.append(f"Save-Offer Routing Table must have >=4 reason rows (found {len(routing_rows)})")

    guard = section_body(text, "## Pause, Downgrade & Ethical Compliance Guardrails").lower()
    if "click" not in guard or ("legal" not in guard and "compliance" not in guard):
        errors.append("Guardrails section must specify click-to-cancel limits and compliance note")

    dunning = section_body(text, "## Failed-Payment Dunning & Smart-Retry Schedule").lower()
    for day_tok in ("day 7", "day 14", "day 21"):
        if day_tok not in dunning:
            errors.append(f"Dunning schedule missing {day_tok} milestone")
    if "retry" not in dunning and "retries" not in dunning:
        errors.append("Dunning schedule must specify automated retry logic")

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
        f"OK: cancel-save-dunning deliverable validated ({len(text.strip())} chars, "
        f"{len(routing_rows)} save-offer routes, 7/14/21-day dunning schedule)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
