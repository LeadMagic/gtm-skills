#!/usr/bin/env python3
"""Tier-2 semantic validator for saas-metrics-calculator deliverables."""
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

PLACEHOLDER_TOKENS = (
    "[company]",
    "[month year]",
    "[one paragraph:",
    "[action 1]",
    "[field]",
    "[value]",
    "[stage]",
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
    cleaned: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        s = re.sub(r"^\d+\.\s*$", "", s)
        if s:
            cleaned.append(s)
    return len(" ".join(cleaned)) >= 20


def parse_money_line(text: str, label: str) -> float | None:
    m = re.search(rf"{re.escape(label)}[^\n$]*\$\s*([0-9,]+(?:\.[0-9]+)?)", text, re.I)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def parse_pct_line(text: str, label: str) -> float | None:
    m = re.search(rf"\b{re.escape(label)}\b[^\n%]*?([0-9]+(?:\.[0-9]+)?)\s*%", text, re.I)
    if not m:
        return None
    return float(m.group(1))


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

    if len(text.strip()) < 900:
        errors.append(f"Deliverable too short ({len(text.strip())} < 900 chars).")

    for tok in PLACEHOLDER_TOKENS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    if re.search(r"\$X\b|\bX%|\bXx\b|\bX mo\b", text):
        errors.append("Unfilled template metric placeholder ($X / X% / Xx) found.")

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

    core = section_body(text, "## Core output")
    for metric_kw in ("nrr", "grr", "cac", "ltv", "burn multiple", "magic number"):
        if metric_kw not in core.lower():
            errors.append(f"Core output missing required SaaS metric: {metric_kw}")

    begin_arr = parse_money_line(core, "Beginning ARR")
    exp_arr = parse_money_line(core, "Expansion ARR")
    con_arr = parse_money_line(core, "Contraction ARR")
    churn_arr = parse_money_line(core, "Churned ARR")
    end_arr = parse_money_line(core, "Ending Retained ARR")
    stated_nrr = parse_pct_line(core, "NRR")
    stated_grr = parse_pct_line(core, "GRR")

    if None in (begin_arr, exp_arr, con_arr, churn_arr, end_arr, stated_nrr, stated_grr):
        errors.append(
            "Core output must include numeric ARR bridge rows (Beginning ARR, Expansion ARR, Contraction ARR, Churned ARR, Ending Retained ARR) plus GRR % and NRR %."
        )
    elif begin_arr <= 0:
        errors.append("Beginning ARR must be > 0.")
    else:
        expected_end = begin_arr + exp_arr - con_arr - churn_arr
        if abs(expected_end - end_arr) > 1.0:
            errors.append(
                f"ARR bridge mismatch: begin({begin_arr:.0f}) + exp({exp_arr:.0f}) - con({con_arr:.0f}) - churn({churn_arr:.0f}) = {expected_end:.0f}, stated {end_arr:.0f}."
            )
        expected_nrr = (expected_end / begin_arr) * 100.0
        expected_grr = ((begin_arr - con_arr - churn_arr) / begin_arr) * 100.0
        if abs(expected_nrr - stated_nrr) > 0.2:
            errors.append(f"NRR mismatch (>0.2pp): recomputed {expected_nrr:.2f}%, stated {stated_nrr:.2f}%.")
        if abs(expected_grr - stated_grr) > 0.2:
            errors.append(f"GRR mismatch (>0.2pp): recomputed {expected_grr:.2f}%, stated {stated_grr:.2f}%.")

    if errors:
        print("SaaS Metrics check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: saas-metrics-calculator deliverable validated ({len(text.strip())} chars, NRR bridge verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
