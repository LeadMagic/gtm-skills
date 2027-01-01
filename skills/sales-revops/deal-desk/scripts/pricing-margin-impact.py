#!/usr/bin/env python3
"""Model stacked discounts, payment-terms financing drag, realized gross margin, and approval tier."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = {"tier_id", "min_stacked_discount_pct", "max_stacked_discount_pct", "min_realized_margin_pct", "approver_role", "required_give_get"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute stacked discount effective rate, financing drag, realized gross margin, and approval tier."
    )
    parser.add_argument("matrix_csv", help="Path to discount-approval-matrix.csv")
    parser.add_argument("--list-arr", type=float, default=100000.0, help="List ARR in USD (default: 100000)")
    parser.add_argument("--line-discount-pct", type=float, default=10.0, help="Line-item discount pct (default: 10)")
    parser.add_argument("--multiyear-discount-pct", type=float, default=5.0, help="Multi-year discount pct (default: 5)")
    parser.add_argument("--upfront-discount-pct", type=float, default=0.0, help="Upfront payment discount pct (default: 0)")
    parser.add_argument("--payment-terms-days", type=int, default=30, help="Net payment terms in days (default: 30)")
    parser.add_argument("--cost-of-capital-pct", type=float, default=10.0, help="Annual cost of capital pct (default: 10)")
    parser.add_argument("--cogs-pct", type=float, default=20.0, help="COGS as pct of List ARR (default: 20)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = Path(args.matrix_csv)
    if not path.is_file():
        print(f"Error: matrix file not found: {path}", file=sys.stderr)
        return 2

    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"Error reading {path}: {exc}", file=sys.stderr)
        return 2

    if not raw.strip():
        print(f"Error: matrix CSV is empty: {path}", file=sys.stderr)
        return 2

    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not REQUIRED_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(REQUIRED_COLS - set(reader.fieldnames or []))
        print(f"Error: matrix CSV missing columns: {', '.join(missing)}", file=sys.stderr)
        return 2

    tiers = []
    for idx, row in enumerate(reader, start=2):
        try:
            tiers.append({
                "tier_id": row["tier_id"].strip(),
                "min_disc": float(row["min_stacked_discount_pct"]),
                "max_disc": float(row["max_stacked_discount_pct"]),
                "min_margin": float(row["min_realized_margin_pct"]),
                "approver_role": row["approver_role"].strip(),
                "required_give_get": row["required_give_get"].strip(),
            })
        except (ValueError, KeyError) as exc:
            print(f"Error: invalid matrix row {idx}: {exc}", file=sys.stderr)
            return 2

    if not tiers:
        print("Error: matrix CSV has no tier rows", file=sys.stderr)
        return 2

    if args.list_arr <= 0 or not (0 <= args.line_discount_pct <= 100) or not (0 <= args.multiyear_discount_pct <= 100) or not (0 <= args.upfront_discount_pct <= 100) or args.payment_terms_days < 0 or not (0 <= args.cogs_pct < 100):
        print("Error: invalid numeric arguments (list_arr > 0, discounts in [0,100], cogs_pct < 100)", file=sys.stderr)
        return 2

    # Compounded stacked discount
    net_factor = (
        (1.0 - args.line_discount_pct / 100.0)
        * (1.0 - args.multiyear_discount_pct / 100.0)
        * (1.0 - args.upfront_discount_pct / 100.0)
    )
    effective_discount_pct = round((1.0 - net_factor) * 100.0, 2)
    net_arr = round(args.list_arr * net_factor, 2)
    financing_drag = round(net_arr * (args.cost_of_capital_pct / 100.0) * (args.payment_terms_days / 365.0), 2)
    cogs_usd = round(args.list_arr * (args.cogs_pct / 100.0), 2)
    realized_gross_profit = round(net_arr - financing_drag - cogs_usd, 2)
    realized_margin_pct = round((realized_gross_profit / net_arr) * 100.0, 2) if net_arr > 0 else 0.0

    matched_tier = tiers[-1]
    for t in tiers:
        if t["min_disc"] <= effective_discount_pct <= t["max_disc"] and realized_margin_pct >= t["min_margin"]:
            matched_tier = t
            break

    result = {
        "list_arr_usd": round(args.list_arr, 2),
        "stacked_effective_discount_pct": effective_discount_pct,
        "net_arr_usd": net_arr,
        "payment_terms_days": args.payment_terms_days,
        "financing_drag_usd": financing_drag,
        "cogs_usd": cogs_usd,
        "realized_gross_profit_usd": realized_gross_profit,
        "realized_gross_margin_pct": realized_margin_pct,
        "approval_tier": matched_tier["tier_id"],
        "approver_role": matched_tier["approver_role"],
        "required_give_get": matched_tier["required_give_get"],
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Deal Desk Margin & Approval Model (List ARR ${args.list_arr:,.2f})")
        print(f"  Stacked Effective Discount: {effective_discount_pct}% -> Net ARR: ${net_arr:,.2f}")
        print(f"  Financing Drag (Net-{args.payment_terms_days}): ${financing_drag:,.2f} | COGS: ${cogs_usd:,.2f}")
        print(f"  Realized Gross Margin: {realized_margin_pct}% (${realized_gross_profit:,.2f})")
        print(f"  Approval Tier: {matched_tier['tier_id']} ({matched_tier['approver_role']}) — Give-Get: {matched_tier['required_give_get']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
