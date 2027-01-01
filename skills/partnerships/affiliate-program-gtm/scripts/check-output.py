#!/usr/bin/env python3
"""Tier-2 semantic validator for affiliate-program-gtm deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Program Scope & Distinction",
    "## Commission Base, Payout Structure & CAC Payback Guardrails",
    "## Attribution, Cookie Window & Clawback Rules",
    "## Fraud, Brand-Bidding & Compliance Controls",
    "## ICP Affiliate Recruitment & 30-Day Activation Sprint",
    "## Quality Check",
]

PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[partnerstack / impact",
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

    comm = section_body(text, "## Commission Base, Payout Structure & CAC Payback Guardrails").lower()
    if "net cash" not in comm or ("refund" not in comm and "discount" not in comm):
        errors.append("Commission section must define net cash collected (post-discounts & refunds).")
    if "payback" not in comm:
        errors.append("Commission section must include CAC payback guardrails.")
    if "gross arr" in comm and "never" not in comm and "not" not in comm:
        errors.append("Commission base cannot be gross ARR without explicit exclusion.")
    if "lifetime" in comm and "cap" not in comm and "no lifetime" not in comm and "rather than" not in comm:
        errors.append("Uncapped lifetime recurring commissions detected without explicit duration cap.")

    fraud = section_body(text, "## Fraud, Brand-Bidding & Compliance Controls").lower()
    for required_ctrl in ("brand", "coupon", "self-referral", "ftc"):
        if required_ctrl not in fraud:
            errors.append(f"Fraud controls missing required guardrail: {required_ctrl}")

    attr = section_body(text, "## Attribution, Cookie Window & Clawback Rules").lower()
    if "cookie" not in attr or "clawback" not in attr:
        errors.append("Attribution section must specify cookie window and clawback rules.")

    if errors:
        print("Affiliate Program GTM check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: affiliate-program-gtm deliverable validated ({len(text.strip())} chars).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
