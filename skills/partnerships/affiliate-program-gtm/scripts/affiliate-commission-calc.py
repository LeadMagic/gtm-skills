#!/usr/bin/env python3
"""Reconcile affiliate net-cash commission base, recurring liability, and CAC payback."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_CSV_COLS = (
    "cohort_id",
    "tier",
    "customers",
    "monthly_arpa",
    "gross_collected_12m",
    "discounts_12m",
    "refunds_12m",
    "commission_rate_pct",
    "months_paid",
)


def parse_float(raw: str, field: str, row_num: int, allow_zero: bool = True) -> float:
    try:
        val = float((raw or "").strip().replace(",", "").replace("$", ""))
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid number for {field}: {raw!r}") from exc
    if val < 0 or (not allow_zero and val == 0):
        raise ValueError(f"Row {row_num}: {field} must be {'>= 0' if allow_zero else '> 0'} (got {val})")
    return val


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Model affiliate net-cash commission liability and CAC payback against policy JSON."
    )
    parser.add_argument("policy_json", help="Path to affiliate commission policy JSON")
    parser.add_argument("cohorts_csv", help="Path to affiliate cohort revenue CSV")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return exit code 1 if any cohort breaches payback or margin ceilings",
    )
    args = parser.parse_args()

    policy_path = Path(args.policy_json)
    csv_path = Path(args.cohorts_csv)
    if not policy_path.is_file():
        print(f"Error: policy JSON not found: {policy_path}", file=sys.stderr)
        return 2
    if not csv_path.is_file():
        print(f"Error: cohort CSV not found: {csv_path}", file=sys.stderr)
        return 2

    try:
        policy_raw = policy_path.read_text(encoding="utf-8", errors="strict")
        if not policy_raw.strip():
            raise ValueError("Policy JSON is empty")
        policy = json.loads(policy_raw)
        if not isinstance(policy, dict):
            raise ValueError("Policy JSON must be an object")
        gross_margin_pct = float(policy["gross_margin_pct"])
        max_payback = float(policy["max_cac_payback_months"])
        max_margin_share = float(policy["max_commission_to_gross_profit_pct"])
        duration_cap = int(policy["recurring_duration_cap_months"])
        platform_fee = float(policy.get("platform_fee_per_conversion_usd", 0.0))
        if gross_margin_pct <= 0 or gross_margin_pct > 100:
            raise ValueError("gross_margin_pct must be in (0, 100]")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"Error: malformed policy JSON: {exc}", file=sys.stderr)
        return 2

    try:
        csv_raw = csv_path.read_text(encoding="utf-8", errors="strict")
        if not csv_raw.strip():
            raise ValueError("Cohort CSV is empty")
        reader = csv.DictReader(csv_raw.splitlines())
        if not reader.fieldnames:
            raise ValueError("Cohort CSV has no header row")
        missing = [c for c in REQUIRED_CSV_COLS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required CSV columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError("Cohort CSV has 0 data rows")

        cohort_results: list[dict[str, object]] = []
        breaches: list[str] = []
        total_net_cash = 0.0
        total_commission = 0.0
        total_gross_profit = 0.0

        for idx, row in enumerate(rows, start=2):
            cid = (row.get("cohort_id") or "").strip()
            tier = (row.get("tier") or "").strip()
            if not cid or not tier:
                raise ValueError(f"Row {idx}: missing cohort_id or tier")
            customers = int(parse_float(row.get("customers", ""), "customers", idx, allow_zero=False))
            arpa = parse_float(row.get("monthly_arpa", ""), "monthly_arpa", idx, allow_zero=False)
            gross = parse_float(row.get("gross_collected_12m", ""), "gross_collected_12m", idx, allow_zero=False)
            discounts = parse_float(row.get("discounts_12m", ""), "discounts_12m", idx)
            refunds = parse_float(row.get("refunds_12m", ""), "refunds_12m", idx)
            rate_pct = parse_float(row.get("commission_rate_pct", ""), "commission_rate_pct", idx)
            months_paid = int(parse_float(row.get("months_paid", ""), "months_paid", idx, allow_zero=False))

            net_cash = gross - discounts - refunds
            if net_cash <= 0:
                raise ValueError(f"Row {idx}: net cash collected <= 0 ({net_cash})")

            commission_liability = net_cash * (rate_pct / 100.0)
            total_acq_cost = commission_liability + (customers * platform_fee)
            monthly_gp_total = customers * arpa * (gross_margin_pct / 100.0)
            payback_months = total_acq_cost / monthly_gp_total
            gross_profit_12m = net_cash * (gross_margin_pct / 100.0)
            comm_to_gp_pct = (total_acq_cost / gross_profit_12m) * 100.0

            row_breaches: list[str] = []
            if payback_months > max_payback:
                row_breaches.append(f"payback {payback_months:.2f}m > {max_payback:.2f}m")
            if comm_to_gp_pct > max_margin_share:
                row_breaches.append(f"cost/GP {comm_to_gp_pct:.1f}% > {max_margin_share:.1f}%")
            if months_paid > duration_cap:
                row_breaches.append(f"months_paid {months_paid} > cap {duration_cap}")
            if row_breaches:
                breaches.append(f"{cid} ({tier}): " + "; ".join(row_breaches))

            total_net_cash += net_cash
            total_commission += commission_liability
            total_gross_profit += gross_profit_12m

            cohort_results.append(
                {
                    "cohort_id": cid,
                    "tier": tier,
                    "customers": customers,
                    "gross_collected_12m": round(gross, 2),
                    "discounts_12m": round(discounts, 2),
                    "refunds_12m": round(refunds, 2),
                    "net_cash_base": round(net_cash, 2),
                    "commission_rate_pct": rate_pct,
                    "commission_liability_usd": round(commission_liability, 2),
                    "cac_payback_months": round(payback_months, 2),
                    "commission_to_gross_profit_pct": round(comm_to_gp_pct, 2),
                    "policy_compliant": len(row_breaches) == 0,
                    "breaches": row_breaches,
                }
            )
    except (OSError, csv.Error, ValueError) as exc:
        print(f"Error: malformed cohort CSV: {exc}", file=sys.stderr)
        return 2

    gate_passed = len(breaches) == 0
    payload = {
        "policy_commission_base": policy.get("commission_base", "net_cash_collected"),
        "gross_margin_pct": gross_margin_pct,
        "max_cac_payback_months": max_payback,
        "max_commission_to_gross_profit_pct": max_margin_share,
        "total_net_cash_base": round(total_net_cash, 2),
        "total_commission_liability_usd": round(total_commission, 2),
        "blended_commission_to_gross_profit_pct": round((total_commission / total_gross_profit) * 100.0, 2),
        "all_cohorts_compliant": gate_passed,
        "breaches": breaches,
        "cohorts": cohort_results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Affiliate Commission Model ({len(cohort_results)} cohorts | "
            f"NetCash=${total_net_cash:,.0f} | Liability=${total_commission:,.0f} | "
            f"Compliant={gate_passed})"
        )
        for c in cohort_results:
            print(
                f"  - {c['cohort_id']} ({c['tier']}): net_cash=${c['net_cash_base']:,.0f}, "
                f"liability=${c['commission_liability_usd']:,.0f}, "
                f"payback={c['cac_payback_months']:.2f}m, "
                f"cost/GP={c['commission_to_gross_profit_pct']:.1f}%"
            )
        if breaches:
            print("Policy breaches detected:", file=sys.stderr)
            for b in breaches:
                print(f"  - {b}", file=sys.stderr)

    if args.strict and not gate_passed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
