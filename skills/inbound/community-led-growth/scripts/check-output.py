#!/usr/bin/env python3
"""Tier-2 semantic validator for community-led-growth deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Owned vs. Rented Community Strategy & SPACES Objective",
    "## Consent-First Community-to-Pipeline & CQL Policy",
    "## Member Onboarding & Activation Loop",
    "## Ambassador Tiers & Discourse Mining Cadence",
    "## Pipeline & Retention Attribution Model",
    "## Quality Check",
]

PLACEHOLDER_TOKENS = (
    "[community name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[slack / circle / discord]",
    "[support / product /",
    "[secondary pillar]",
    "[insert ",
    "tbd",
    "todo",
)

BAD_COLD_DM_ALLOW = re.compile(r"(zero|no|never|prohibit|forbid|ban|disallow|without)", re.IGNORECASE)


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
        if not in_code and re.match(r"^##\s+\S", line):
            break
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def has_substantive_content(body: str) -> bool:
    cleaned: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        if s:
            cleaned.append(s)
    return len(" ".join(cleaned)) >= 25


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-output.py <path/to/deliverable.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < 1000:
        errors.append(f"Deliverable too short ({len(text.strip())} < 1000 chars).")

    for tok in PLACEHOLDER_TOKENS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,45}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)}).")

    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        errors.append("Missing required sections: " + ", ".join(missing))

    empty = [s for s in REQUIRED_SECTIONS if s in text and not has_substantive_content(section_body(text, s))]
    if empty:
        errors.append("Empty or hollow sections: " + ", ".join(empty))

    spaces = section_body(text, "## Owned vs. Rented Community Strategy & SPACES Objective").lower()
    if not any(p in spaces for p in ("support", "product", "acquisition", "contribution", "engagement", "success")):
        errors.append("Strategy section must identify a SPACES pillar.")
    if "owned" not in spaces or "rented" not in spaces:
        errors.append("Strategy section must distinguish owned community vs rented channels.")

    cql = section_body(text, "## Consent-First Community-to-Pipeline & CQL Policy")
    cql_lower = cql.lower()
    if "cold-dm" not in cql_lower and "cold dm" not in cql_lower and "unsolicited" not in cql_lower:
        errors.append("CQL policy must explicitly address zero cold-DM / unsolicited outreach rules.")
    else:
        for line in cql.splitlines():
            if ("cold-dm" in line.lower() or "cold dm" in line.lower()) and not BAD_COLD_DM_ALLOW.search(line):
                errors.append(f"CQL policy must prohibit cold-DMs (found non-prohibitive line): {line[:90]}")
    if "consent" not in cql_lower and "opt-in" not in cql_lower:
        errors.append("CQL policy must require explicit member consent or opt-in.")

    attr = section_body(text, "## Pipeline & Retention Attribution Model").lower()
    if "sourced" not in attr or "influenced" not in attr:
        errors.append("Attribution model must separate sourced vs influenced pipeline.")
    if "retention" not in attr:
        errors.append("Attribution model must track retention delta.")

    if errors:
        print("Community-Led Growth check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: community-led-growth deliverable validated ({len(text.strip())} chars).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
