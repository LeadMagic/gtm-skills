#!/usr/bin/env python3
"""Tier-2 semantic validator for paid-advertising cross-platform allocator deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Channel Allocation & Playbook Routing",
    "## Blended CAC & Margin-Adjusted ROAS Scenarios",
    "## Cross-Platform Tracking & Attribution Governance",
    "## Quality Check",
    "## Next Steps",
]

PLACEHOLDERS = (
    "[company name",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$total budget]",
    "[$li_spend]",
    "[$spend_",
    "[leads_",
    "[action 1]",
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

    if len(text.strip()) < 900:
        errors.append("Deliverable too short (<900 chars); cannot be a hollow skeleton.")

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

    # Domain rule 1: Reject legacy LinkedIn Text Ads recommendation
    for m in re.finditer(r"\btext ads?\b", lower):
        ctx_window = lower[max(0, m.start() - 35) : min(len(lower), m.end() + 25)]
        if not any(neg in ctx_window for neg in ("never", "zero", "no ", "exclude", "avoid", "forbidden", "without")):
            errors.append("Legacy LinkedIn 'Text Ads' recommendation detected; use Thought Leader, Document, Single Image, or Video.")
            break

    # Domain rule 2: Playbook routing must reference dedicated playbooks
    alloc_sec = extract_section(text, "## Channel Allocation & Playbook Routing").lower()
    if alloc_sec:
        for pb in ("google-ads-playbook", "linkedin-ads-playbook", "meta-b2b-ads-playbook"):
            if pb not in alloc_sec:
                errors.append(f"Channel Allocation must route to '{pb}'.")

    # Domain rule 3: Reconcile 3-scenario math
    scen_sec = extract_section(text, "## Blended CAC & Margin-Adjusted ROAS Scenarios")
    scenario_rows = [
        line for line in scen_sec.splitlines()
        if line.strip().startswith("|")
        and any(tag in line.lower() for tag in ("conservative", "base", "scale"))
    ]
    if len(scenario_rows) < 3:
        errors.append("Scenario table must include Conservative (-20%), Base (100%), and Scale (+30%) rows.")
    else:
        for row in scenario_rows:
            cols = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cols) < 10:
                errors.append(f"Scenario row has fewer than 10 columns: {row}")
                continue
            spend = parse_num(cols[1])
            deals = parse_num(cols[4])
            won_arr = parse_num(cols[5])
            gp = parse_num(cols[6])
            cac = parse_num(cols[7])
            groas = parse_num(cols[8])
            mroas = parse_num(cols[9])
            if None in (spend, deals, won_arr, gp, cac, groas, mroas):
                errors.append(f"Scenario row has non-numeric values: {cols[0]}")
                continue
            if deals > 0 and abs((spend / deals) - cac) > max(20.0, cac * 0.03):
                errors.append(f"{cols[0]} Blended CAC (${cac:,.2f}) does not reconcile with Spend/Deals (${spend/deals:,.2f}).")
            if spend > 0:
                if abs((won_arr / spend) - groas) > max(0.2, (won_arr / spend) * 0.04):
                    errors.append(f"{cols[0]} Gross ROAS ({groas}x) does not reconcile with Won ARR/Spend ({won_arr/spend:.2f}x).")
                if abs((gp / spend) - mroas) > max(0.2, (gp / spend) * 0.04):
                    errors.append(f"{cols[0]} Margin-Adj ROAS ({mroas}x) does not reconcile with Gross Profit/Spend ({gp/spend:.2f}x).")

    if errors:
        print("Paid Advertising check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: paid-advertising deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
