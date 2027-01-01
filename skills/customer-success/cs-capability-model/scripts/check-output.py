#!/usr/bin/env python3
"""Validate a completed cs-capability-model deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Segment & CS Maturity Diagnostic",
    "## 7-Capability RACI Ownership Matrix",
    "## Segment Cost-to-Serve Unit Economics",
    "## Onboarding Specialization & Anti-Concierge Guardrails",
    "## ABC²AI Strategic Account Cadence",
    "## Quality Check",
]
SEVEN_CAPABILITIES = [
    "support",
    "onboarding",
    "adoption",
    "engagement",
    "feedback",
    "renewal",
    "expansion",
]
ABC2AI_STEPS = [
    "assess",
    "build",
    "commit",
    "collaborate",
    "adopt",
    "impact",
]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$amount]",
    "[a: role, r: role]",
    "[$acv]",
    "[hrs]",
    "[$cost]",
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

    raci_body = section_body(text, "## 7-Capability RACI Ownership Matrix").lower()
    missing_caps = [cap for cap in SEVEN_CAPABILITIES if cap not in raci_body]
    if missing_caps:
        errors.append("RACI matrix missing capabilities: " + ", ".join(missing_caps))

    cts_body = section_body(text, "## Segment Cost-to-Serve Unit Economics").lower()
    for req in ("csm", "onboarding", "support", "eng", "%"):
        if req not in cts_body:
            errors.append(f"Cost-to-Serve section missing '{req}' input or % of ARR ratio")

    abc_body = section_body(text, "## ABC²AI Strategic Account Cadence").lower()
    missing_steps = [step for step in ABC2AI_STEPS if step not in abc_body]
    if missing_steps:
        errors.append("ABC2AI cadence missing steps: " + ", ".join(missing_steps))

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
        f"OK: cs-capability-model deliverable validated ({len(text.strip())} chars, "
        "7 capabilities, cost-to-serve ratios, 6 ABC2AI steps)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
