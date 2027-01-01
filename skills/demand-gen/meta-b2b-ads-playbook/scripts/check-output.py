#!/usr/bin/env python3
"""Tier-2 semantic validator for meta-b2b-ads-playbook deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## ABO to CBO & Advantage+ Progression",
    "## Creative Volume & Angle Rotation",
    "## Pixel, CAPI Deduplication (event_id) & Offline Sync",
    "## High-Intent Lead Forms & Overlap Suppression",
    "## Margin-Adjusted ROAS & CAC Forecast",
    "## Launch & Governance Checklist",
]

PLACEHOLDERS = (
    "[company name",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$monthly budget]",
    "[gross margin%]",
    "[$abo budget]",
    "[$spend]",
    "[$won arr]",
    "[$gross profit]",
    "[$cac]",
    "tbd",
    "todo",
)


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def has_substantive_content(body: str) -> bool:
    lines = []
    for raw in body.splitlines():
        s = raw.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        if s:
            lines.append(s)
    return len(" ".join(lines)) >= 20


def parse_metric(sec: str, label: str) -> float | None:
    m = re.search(rf"\|\s*{re.escape(label)}\s*\|\s*\$?([0-9,]+(?:\.[0-9]+)?)x?\s*\|", sec, re.I)
    return float(m.group(1).replace(",", "")) if m else None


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
        errors.append("Deliverable too short (<1000 chars); cannot be a hollow skeleton.")

    for tok in PLACEHOLDERS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z$][^\]\n]{2,40}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)}).")

    for sec in REQUIRED_SECTIONS:
        body = extract_section(text, sec)
        if not body:
            errors.append(f"Missing or empty required section: {sec}")
        elif not has_substantive_content(body):
            errors.append(f"Hollow or boilerplate-only section: {sec}")

    # Domain rule 1: CAPI event_id deduplication required
    capi_sec = extract_section(text, "## Pixel, CAPI Deduplication (event_id) & Offline Sync").lower()
    if capi_sec:
        if "event_id" not in capi_sec or "capi" not in capi_sec:
            errors.append("CAPI section must explicitly specify CAPI and event_id deduplication.")
        if any(bad in capi_sec for bad in ("no deduplication", "without event_id", "pixel only")):
            errors.append("CAPI event_id deduplication cannot be disabled or pixel-only.")

    # Domain rule 2: ABO -> CBO graduation rule
    abo_sec = extract_section(text, "## ABO to CBO & Advantage+ Progression").lower()
    if abo_sec and ("abo" not in abo_sec or "cbo" not in abo_sec):
        errors.append("Progression section must define ABO to CBO graduation criteria.")

    # Math reconciliation on Margin-Adjusted ROAS & CAC Forecast
    econ_sec = extract_section(text, "## Margin-Adjusted ROAS & CAC Forecast")
    if econ_sec:
        spend_m = re.search(r"Monthly Spend\s*=\s*`?\$?([0-9,]+(?:\.[0-9]+)?)`?", econ_sec, re.I)
        margin_m = re.search(r"Gross Margin\s*=\s*`?([0-9]+(?:\.[0-9]+)?)%?`?", econ_sec, re.I)
        deals = parse_metric(econ_sec, "Won Deals")
        won_arr = parse_metric(econ_sec, "Won ARR")
        gross_profit = parse_metric(econ_sec, "Gross Profit")
        cac = parse_metric(econ_sec, "CAC")
        gross_roas = parse_metric(econ_sec, "Gross ROAS")
        margin_roas = parse_metric(econ_sec, "Margin-Adjusted ROAS")

        if None in (deals, won_arr, gross_profit, cac, gross_roas, margin_roas) or not spend_m:
            errors.append("Forecast table must include Monthly Spend, Won Deals, Won ARR, Gross Profit, CAC, Gross ROAS, and Margin-Adjusted ROAS.")
        else:
            spend = float(spend_m.group(1).replace(",", ""))
            if deals > 0 and abs((spend / deals) - cac) > max(5.0, cac * 0.03):
                errors.append(f"CAC (${cac:.2f}) does not reconcile with Spend/Won Deals (${spend/deals:.2f}).")
            if spend > 0:
                exp_groas = won_arr / spend
                exp_mroas = gross_profit / spend
                if abs(exp_groas - gross_roas) > max(0.2, exp_groas * 0.04):
                    errors.append(f"Gross ROAS ({gross_roas}x) does not reconcile with Won ARR/Spend ({exp_groas:.2f}x).")
                if abs(exp_mroas - margin_roas) > max(0.2, exp_mroas * 0.04):
                    errors.append(f"Margin-Adjusted ROAS ({margin_roas}x) does not reconcile with Gross Profit/Spend ({exp_mroas:.2f}x).")
            if margin_m:
                gm = float(margin_m.group(1))
                gm_frac = gm / 100.0 if gm > 1 else gm
                exp_gp = won_arr * gm_frac
                if abs(exp_gp - gross_profit) > max(50.0, exp_gp * 0.03):
                    errors.append(f"Gross Profit (${gross_profit:,.2f}) does not reconcile with Won ARR * Gross Margin (${exp_gp:,.2f}).")

    if errors:
        print("Meta B2B Ads Playbook check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: meta-b2b-ads-playbook deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
