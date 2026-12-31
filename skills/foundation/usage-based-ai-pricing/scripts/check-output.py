#!/usr/bin/env python3
"""Validate Usage-Based AI Pricing deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Charge-Metric Decision Matrix",
    "## Credit-to-Unit Conversion Table",
    "## Commit, Drawdown & Overage Rate Card",
    "## Unit-Cost Gross-Margin Model (P50 / P95 / P99)",
    "## Seat-to-Usage Migration Guardrails (Hypothetical Examples)",
]

PLACEHOLDERS = ("[$TBD]", "[TBD%]", "[TBD]", "[Product / Tier — Hypothetical]")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_number(line: str, label: str) -> float | None:
    m = re.search(rf"{re.escape(label)}[^\d$]*\$?([0-9,]+(?:\.[0-9]+)?)", line, re.I)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-output.py <path/to/deliverable.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []

    if len(text.strip()) < 1000:
        errors.append("Deliverable too short (<1000 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    if not re.search(r"not\s+(?:constitute\s+)?(?:formal\s+)?(?:accounting|financial\s+advice)", text, re.I):
        errors.append("Deliverable must include a non-accounting / non-financial-advice disclaimer.")

    matrix = extract_section(text, "## Charge-Metric Decision Matrix")
    for model in ("seat", "consumption", "credit", "outcome", "hybrid"):
        if model not in matrix.lower():
            errors.append(f"Charge-Metric Decision Matrix missing '{model}' model row.")

    rate_card = extract_section(text, "## Commit, Drawdown & Overage Rate Card")
    commit_spend = parse_number(rate_card, "Committed Spend")
    inc_credits = parse_number(rate_card, "Included Credits")
    eff_rate = parse_number(rate_card, "Effective Credit Rate")
    overage_rate = parse_number(rate_card, "Overage Rate")
    if None in (commit_spend, inc_credits, eff_rate, overage_rate) or inc_credits == 0:
        errors.append("Rate Card must include numeric Committed Spend, Included Credits, Effective Credit Rate, and Overage Rate.")
    else:
        recomputed_eff = commit_spend / inc_credits
        if abs(recomputed_eff - eff_rate) > 0.01:
            errors.append(f"Effective Credit Rate mismatch: {commit_spend}/{inc_credits}={recomputed_eff:.4f} vs stated {eff_rate:.4f}.")
    if not re.search(r"rollover|expir", rate_card, re.I):
        errors.append("Rate Card must state an explicit Rollover / Expiry Rule.")

    gm_sec = extract_section(text, "## Unit-Cost Gross-Margin Model (P50 / P95 / P99)")
    margin_exception = "margin exception" in text.lower()
    for scen in ("P50", "P95", "P99"):
        row = next((l for l in gm_sec.splitlines() if scen in l and "|" in l), "")
        if not row:
            errors.append(f"Gross-Margin Model missing {scen} row.")
            continue
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 4:
            errors.append(f"{scen} row must have Scenario, Unit Price, Unit Cost, and Gross Margin % columns.")
            continue
        m_p = re.search(r"\$?([0-9]+(?:\.[0-9]+)?)", cells[1])
        m_c = re.search(r"\$?([0-9]+(?:\.[0-9]+)?)", cells[2])
        m_g = re.search(r"([0-9]+(?:\.[0-9]+)?)\s*%", cells[3])
        if not (m_p and m_c and m_g):
            errors.append(f"{scen} row must contain numeric Unit Price, Unit Cost, and Gross Margin %.")
            continue
        price, cost, stated_gm = float(m_p.group(1)), float(m_c.group(1)), float(m_g.group(1))
        if price <= 0:
            errors.append(f"{scen} Unit Price must be > 0.")
            continue
        expected_gm = ((price - cost) / price) * 100.0
        if abs(expected_gm - stated_gm) > 0.5:
            errors.append(f"{scen} Gross Margin mismatch >0.5pp: recomputed {expected_gm:.2f}%, stated {stated_gm:.2f}%.")
        if scen == "P95" and price <= cost and not margin_exception:
            errors.append("P95 Unit Cost >= Unit Price without an explicit Margin Exception flag.")

    mig_sec = extract_section(text, "## Seat-to-Usage Migration Guardrails (Hypothetical Examples)")
    for persona in ("low", "median", "high"):
        if persona not in mig_sec.lower():
            errors.append(f"Migration Guardrails table missing '{persona}' persona row.")
    if "hypothetical" not in mig_sec.lower() and "example" not in text.lower():
        errors.append("Migration Guardrails must explicitly label persona impacts as hypothetical examples.")

    if errors:
        print("Usage-Based AI Pricing check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Usage-Based AI Pricing deliverable passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
