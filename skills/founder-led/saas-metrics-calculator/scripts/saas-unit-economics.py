#!/usr/bin/env python3
"""Compute SaaS unit economics and verify ARR bridge math from CSV."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = (
    "period",
    "beginning_arr",
    "expansion_arr",
    "contraction_arr",
    "churned_arr",
    "ending_arr",
    "new_logo_arr",
    "sm_spend_prior_q",
    "new_customers",
    "gross_margin_pct",
    "net_burn_q",
    "net_new_arr_q",
)


def parse_num(raw: str, field: str, row_num: int, positive: bool = False) -> float:
    try:
        val = float((raw or "").strip().replace(",", "").replace("$", ""))
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid number for {field}: {raw!r}") from exc
    if val < 0 or (positive and val <= 0):
        raise ValueError(f"Row {row_num}: {field} must be {'> 0' if positive else '>= 0'} (got {val})")
    return val


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute CAC, gross-margin payback, LTV:CAC, GRR/NRR with bridge verification, Magic Number, and Burn Multiple."
    )
    parser.add_argument("csv_path", help="Path to saas-metrics-input.csv")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    path = Path(args.csv_path)
    if not path.is_file():
        print(f"Error: input CSV not found: {path}", file=sys.stderr)
        return 2

    try:
        raw_text = path.read_text(encoding="utf-8", errors="strict")
    except OSError as exc:
        print(f"Error: could not read {path}: {exc}", file=sys.stderr)
        return 2

    if not raw_text.strip():
        print(f"Error: input CSV is empty: {path}", file=sys.stderr)
        return 2

    try:
        reader = csv.DictReader(raw_text.splitlines())
        if not reader.fieldnames:
            print("Error: CSV has no header row.", file=sys.stderr)
            return 2
        missing = [c for c in REQUIRED_COLS if c not in reader.fieldnames]
        if missing:
            print(f"Error: missing required CSV columns: {', '.join(missing)}", file=sys.stderr)
            return 2
        rows = list(reader)
        if not rows:
            print("Error: CSV contains 0 data rows.", file=sys.stderr)
            return 2

        periods: list[dict[str, object]] = []
        bridge_failures: list[str] = []

        for idx, row in enumerate(rows, start=2):
            period = (row.get("period") or "").strip()
            if not period:
                raise ValueError(f"Row {idx}: missing period")
            begin_arr = parse_num(row.get("beginning_arr", ""), "beginning_arr", idx, positive=True)
            exp_arr = parse_num(row.get("expansion_arr", ""), "expansion_arr", idx)
            con_arr = parse_num(row.get("contraction_arr", ""), "contraction_arr", idx)
            churn_arr = parse_num(row.get("churned_arr", ""), "churned_arr", idx)
            end_arr = parse_num(row.get("ending_arr", ""), "ending_arr", idx, positive=True)
            new_logo = parse_num(row.get("new_logo_arr", ""), "new_logo_arr", idx)
            sm_spend = parse_num(row.get("sm_spend_prior_q", ""), "sm_spend_prior_q", idx, positive=True)
            new_cust = parse_num(row.get("new_customers", ""), "new_customers", idx, positive=True)
            gm_pct = parse_num(row.get("gross_margin_pct", ""), "gross_margin_pct", idx, positive=True)
            if gm_pct > 100:
                raise ValueError(f"Row {idx}: gross_margin_pct > 100 ({gm_pct})")
            net_burn = parse_num(row.get("net_burn_q", ""), "net_burn_q", idx)
            net_new_arr = parse_num(row.get("net_new_arr_q", ""), "net_new_arr_q", idx, positive=True)

            expected_end = begin_arr + exp_arr - con_arr - churn_arr
            bridge_ok = abs(expected_end - end_arr) <= 1.0
            if not bridge_ok:
                bridge_failures.append(
                    f"{period}: begin({begin_arr:.0f}) + exp({exp_arr:.0f}) - con({con_arr:.0f}) - "
                    f"churn({churn_arr:.0f}) = {expected_end:.0f} != end({end_arr:.0f})"
                )

            grr_pct = ((begin_arr - con_arr - churn_arr) / begin_arr) * 100.0
            nrr_pct = (expected_end / begin_arr) * 100.0

            cac = sm_spend / new_cust
            acv = new_logo / new_cust if new_logo > 0 else (begin_arr / new_cust)
            monthly_gp = (acv / 12.0) * (gm_pct / 100.0)
            cac_payback_months = cac / monthly_gp if monthly_gp > 0 else 0.0

            annual_logo_churn = max(0.01, (churn_arr / begin_arr))
            ltv = (acv * (gm_pct / 100.0)) / annual_logo_churn
            ltv_cac = ltv / cac

            magic_number = (net_new_arr * 4.0) / sm_spend
            burn_multiple = net_burn / net_new_arr

            periods.append(
                {
                    "period": period,
                    "bridge_verified": bridge_ok,
                    "expected_ending_arr": round(expected_end, 2),
                    "stated_ending_arr": round(end_arr, 2),
                    "grr_pct": round(grr_pct, 2),
                    "nrr_pct": round(nrr_pct, 2),
                    "cac_usd": round(cac, 2),
                    "cac_payback_months": round(cac_payback_months, 2),
                    "ltv_usd": round(ltv, 2),
                    "ltv_cac_ratio": round(ltv_cac, 2),
                    "magic_number": round(magic_number, 2),
                    "burn_multiple": round(burn_multiple, 2),
                }
            )
    except (csv.Error, ValueError) as exc:
        print(f"Error: malformed CSV input: {exc}", file=sys.stderr)
        return 2

    gate_passed = len(bridge_failures) == 0
    payload = {
        "periods_evaluated": len(periods),
        "bridge_verified": gate_passed,
        "bridge_failures": bridge_failures,
        "periods": periods,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        for p in periods:
            print(
                f"{p['period']}: GRR={p['grr_pct']}% | NRR={p['nrr_pct']}% | CAC=${p['cac_usd']:,.0f} | "
                f"Payback={p['cac_payback_months']}mo | LTV:CAC={p['ltv_cac_ratio']}x | "
                f"Magic={p['magic_number']} | BurnMult={p['burn_multiple']}x | BridgeOK={p['bridge_verified']}"
            )
        if bridge_failures:
            for bf in bridge_failures:
                print(f"FAIL: {bf}", file=sys.stderr)

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
