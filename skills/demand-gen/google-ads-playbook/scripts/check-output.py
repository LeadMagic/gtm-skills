#!/usr/bin/env python3
"""Tier-2 semantic validator for google-ads-playbook deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Campaign Architecture & Intent Tiers",
    "## Performance Max & Brand Exclusion Guardrails",
    "## Quality Score & Search-Term Negative Ops",
    "## Offline Conversion Sync (gclid)",
    "## PPC Unit Economics & 3-Scenario Forecast",
    "## Write-Safety & Launch Checklist",
]

PLACEHOLDERS = (
    "[company name",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$monthly budget]",
    "[$cpc]",
    "[ctr%]",
    "[lp_cvr%]",
    "[$spend_",
    "[clicks_",
    "[leads_",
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


def parse_num(cell: str) -> float | None:
    cleaned = cell.replace("$", "").replace(",", "").replace("x", "").replace("%", "").strip()
    m = re.search(r"-?\d+(?:\.\d+)?", cleaned)
    return float(m.group(0)) if m else None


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

    # Domain rule: PMax Brand Exclusion must be explicitly enabled/configured
    pmax_sec = extract_section(text, "## Performance Max & Brand Exclusion Guardrails").lower()
    if pmax_sec and ("brand exclusion" not in pmax_sec or "none" in pmax_sec and "no brand exclusion" in pmax_sec):
        errors.append("PMax section must explicitly configure Brand Exclusions.")
    if pmax_sec and any(bad in pmax_sec for bad in ("brand exclusion: none", "brand exclusions: disabled", "brand exclusions: no")):
        errors.append("PMax Brand Exclusions cannot be disabled or none.")

    # Domain rule: gclid offline conversion sync must be present
    oci_sec = extract_section(text, "## Offline Conversion Sync (gclid)").lower()
    if oci_sec and ("gclid" not in oci_sec or ("sql" not in oci_sec and "opportunity" not in oci_sec)):
        errors.append("Offline Conversion Sync section must reference gclid and SQL/Opportunity events.")

    # Math reconciliation on PPC Unit Economics & 3-Scenario Forecast
    econ_sec = extract_section(text, "## PPC Unit Economics & 3-Scenario Forecast")
    cpc_m = re.search(r"CPC\s*=\s*`?\$?([0-9,]+(?:\.[0-9]+)?)`?", econ_sec, re.I)
    cpc_val = float(cpc_m.group(1).replace(",", "")) if cpc_m else None

    scenario_rows = [
        line for line in econ_sec.splitlines()
        if line.strip().startswith("|")
        and any(tag in line.lower() for tag in ("conservative", "base", "scale"))
    ]
    if len(scenario_rows) < 3:
        errors.append("PPC forecast table must include all 3 scenarios: Conservative (-20%), Base (100%), Scale (+30%).")
    else:
        for row in scenario_rows:
            cols = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cols) < 11:
                errors.append(f"Forecast row has fewer than 11 columns: {row}")
                continue
            spend = parse_num(cols[1])
            daily = parse_num(cols[2])
            clicks = parse_num(cols[3])
            leads = parse_num(cols[4])
            won_deals = parse_num(cols[6])
            won_arr = parse_num(cols[7])
            cpl = parse_num(cols[8])
            cac = parse_num(cols[9])
            roas = parse_num(cols[10])
            if None in (spend, daily, clicks, leads, won_deals, won_arr, cpl, cac, roas):
                errors.append(f"Forecast row has non-numeric values: {cols[0]}")
                continue
            if abs((spend / 30.44) - daily) > max(2.0, daily * 0.03):
                errors.append(f"{cols[0]} Daily Budget (${daily:.2f}) does not reconcile with Spend/30.44 (${spend/30.44:.2f}).")
            if cpc_val and cpc_val > 0:
                exp_clicks = spend / cpc_val
                if abs(exp_clicks - clicks) > max(5.0, exp_clicks * 0.03):
                    errors.append(f"{cols[0]} Clicks ({clicks}) do not reconcile with Spend/CPC ({exp_clicks:.1f}).")
            if leads > 0:
                exp_cpl = spend / leads
                if abs(exp_cpl - cpl) > max(3.0, exp_cpl * 0.03):
                    errors.append(f"{cols[0]} CPL (${cpl:.2f}) does not reconcile with Spend/Leads (${exp_cpl:.2f}).")
            if won_deals > 0:
                exp_cac = spend / won_deals
                if abs(exp_cac - cac) > max(25.0, exp_cac * 0.03):
                    errors.append(f"{cols[0]} CAC (${cac:.2f}) does not reconcile with Spend/Deals (${exp_cac:.2f}).")
            if spend > 0:
                exp_roas = won_arr / spend
                if abs(exp_roas - roas) > max(0.2, exp_roas * 0.04):
                    errors.append(f"{cols[0]} ROAS ({roas}x) does not reconcile with Won ARR/Spend ({exp_roas:.2f}x).")

    if errors:
        print("Google Ads Playbook check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: google-ads-playbook deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
