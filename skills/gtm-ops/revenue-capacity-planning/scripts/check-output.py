#!/usr/bin/env python3
"""Validate a completed revenue-capacity-planning deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Bottom-Up Ramp & Attainment-Adjusted Capacity Model",
    "## Pipeline Coverage & Demand-Dependency Bridge",
    "## Balanced Territory & Account Allocation Plan",
    "## Phased Hiring-Trigger Cohort Schedule",
    "## PEAS Readiness Scorecard & FAST Governance",
    "## Quality Check",
]
PEAS_PILLARS = ["process", "enablement", "advisory", "systems"]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company name",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$target arr]",
    "[$quota]",
    "[$gross]",
    "[$adjusted]",
    "[$pipeline]",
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

    cap_body = section_body(
        text, "## Bottom-Up Ramp & Attainment-Adjusted Capacity Model"
    ).lower()
    for req in ("ramp", "attainment", "attrition"):
        if req not in cap_body:
            errors.append(
                f"Capacity model must include {req} adjustment (rejects naive headcount*quota)"
            )

    pipe_body = section_body(
        text, "## Pipeline Coverage & Demand-Dependency Bridge"
    ).lower()
    if "coverage" not in pipe_body or not any(
        s in pipe_body for s in ("marketing", "sdr", "inbound", "outbound")
    ):
        errors.append("Pipeline coverage bridge must link coverage ratio to demand sources")

    peas_body = section_body(text, "## PEAS Readiness Scorecard & FAST Governance").lower()
    missing_peas = [p for p in PEAS_PILLARS if p not in peas_body]
    if missing_peas:
        errors.append("PEAS scorecard missing pillars: " + ", ".join(missing_peas))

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
        f"OK: revenue-capacity-planning deliverable validated ({len(text.strip())} chars, "
        "ramp+attainment+attrition model, pipeline bridge, 4 PEAS pillars)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
