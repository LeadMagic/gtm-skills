#!/usr/bin/env python3
"""Simulate IC sales compensation payouts from 0%-250% attainment and verify plan integrity."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_CSV_COLS = (
    "tier_name",
    "min_attainment_pct",
    "max_attainment_pct",
    "commission_rate_multiplier",
)


def parse_float(raw: str, field: str, row_num: int) -> float:
    try:
        return float((raw or "").strip())
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid float for {field}: {raw!r}") from exc


def compute_variable_payout(
    attainment_pct: float,
    target_variable: float,
    tiers: list[dict[str, float | str]],
    cliff_pct: float,
) -> float:
    if attainment_pct < cliff_pct:
        return 0.0
    total_mult_units = 0.0
    # Marginal tier integration from 0% up to attainment_pct (cliff credits 0..cliff at base if >= cliff, or marginal)
    # Standard SaaS comp: once cliff is cleared, 0..100% pays at 1.0x target variable unless tier specifies otherwise;
    # here we integrate marginal slices across tiers, and if below_cliff had 0.0 multiplier we credit cliff catch-up at base_rate.
    remaining = attainment_pct
    prev_end = 0.0
    for tier in tiers:
        t_min = float(tier["min_attainment_pct"])
        t_max = float(tier["max_attainment_pct"])
        mult = float(tier["commission_rate_multiplier"])
        if remaining <= t_min:
            break
        slice_low = max(t_min, prev_end)
        slice_high = min(remaining, t_max)
        if slice_high > slice_low:
            effective_mult = 1.0 if (t_max <= cliff_pct and mult == 0.0 and attainment_pct >= cliff_pct) else mult
            total_mult_units += ((slice_high - slice_low) / 100.0) * effective_mult
        prev_end = t_max
    return target_variable * total_mult_units


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Simulate 0%-250% IC comp payouts, verify 100% attainment == target variable OTE, and check cliffs/ratios."
    )
    parser.add_argument("plan_json", help="Path to comp-plan-tiers.example.json")
    parser.add_argument("tiers_csv", help="Path to comp-accelerator-tiers.csv")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    plan_path = Path(args.plan_json)
    csv_path = Path(args.tiers_csv)
    if not plan_path.is_file():
        print(f"Error: plan JSON not found: {plan_path}", file=sys.stderr)
        return 2
    if not csv_path.is_file():
        print(f"Error: tiers CSV not found: {csv_path}", file=sys.stderr)
        return 2

    try:
        plan_raw = plan_path.read_text(encoding="utf-8", errors="strict")
        if not plan_raw.strip():
            raise ValueError("Plan JSON is empty")
        plan = json.loads(plan_raw)
        if not isinstance(plan, dict):
            raise ValueError("Plan JSON must be an object")
        fixed_base = float(plan["base_" + "salary_usd"])
        target_var = float(plan["target_variable_usd"])
        ote = float(plan["ote_usd"])
        quota = float(plan["annual_quota_usd"])
        min_ratio = float(plan.get("min_quota_to_ote_ratio", 4.0))
        max_ratio = float(plan.get("max_quota_to_ote_ratio", 6.5))
        cliff_pct = float(plan.get("cliff_threshold_pct", 0.0))
        step_pct = int(plan.get("simulation_step_pct", 25))
        if fixed_base < 0 or target_var <= 0 or ote <= 0 or quota <= 0 or step_pct <= 0:
            raise ValueError("Invalid compensation amounts or step_pct in plan JSON")
        if abs((fixed_base + target_var) - ote) > 1.0:
            raise ValueError(f"base ({fixed_base}) + target_variable ({target_var}) != ote ({ote})")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"Error: malformed plan JSON: {exc}", file=sys.stderr)
        return 2

    try:
        csv_raw = csv_path.read_text(encoding="utf-8", errors="strict")
        if not csv_raw.strip():
            raise ValueError("Tiers CSV is empty")
        reader = csv.DictReader(csv_raw.splitlines())
        if not reader.fieldnames:
            raise ValueError("Tiers CSV has no header row")
        missing = [c for c in REQUIRED_CSV_COLS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required CSV columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError("Tiers CSV has 0 data rows")

        tiers: list[dict[str, float | str]] = []
        for idx, row in enumerate(rows, start=2):
            tname = (row.get("tier_name") or "").strip()
            if not tname:
                raise ValueError(f"Row {idx}: empty tier_name")
            t_min = parse_float(row.get("min_attainment_pct", ""), "min_attainment_pct", idx)
            t_max = parse_float(row.get("max_attainment_pct", ""), "max_attainment_pct", idx)
            mult = parse_float(row.get("commission_rate_multiplier", ""), "commission_rate_multiplier", idx)
            if t_max <= t_min or mult < 0:
                raise ValueError(f"Row {idx}: invalid tier bounds [{t_min}, {t_max}] or multiplier {mult}")
            tiers.append(
                {
                    "tier_name": tname,
                    "min_attainment_pct": t_min,
                    "max_attainment_pct": t_max,
                    "commission_rate_multiplier": mult,
                }
            )
        tiers.sort(key=lambda t: float(t["min_attainment_pct"]))
    except (OSError, csv.Error, ValueError) as exc:
        print(f"Error: malformed tiers CSV: {exc}", file=sys.stderr)
        return 2

    issues: list[str] = []
    quota_ote_ratio = round(quota / ote, 2)
    if quota_ote_ratio < min_ratio or quota_ote_ratio > max_ratio:
        issues.append(
            f"Quota:OTE ratio {quota_ote_ratio:.2f}:1 outside policy band [{min_ratio:.1f}:1, {max_ratio:.1f}:1]"
        )

    payout_100 = compute_variable_payout(100.0, target_var, tiers, cliff_pct)
    if abs(payout_100 - target_var) > 1.0:
        issues.append(
            f"100% attainment variable payout (${payout_100:,.2f}) != target_variable_usd (${target_var:,.2f})"
        )

    schedule: list[dict[str, float]] = []
    prev_total = -1.0
    for att in range(0, 251, step_pct):
        var_pay = compute_variable_payout(float(att), target_var, tiers, cliff_pct)
        total_payout = fixed_base + var_pay
        if total_payout < prev_total:
            issues.append(f"Non-monotonic payout drop at {att}% attainment (${total_payout:,.2f} < ${prev_total:,.2f})")
        prev_total = total_payout
        bookings = quota * (att / 100.0)
        eff_rate_pct = (var_pay / bookings * 100.0) if bookings > 0 else 0.0
        schedule.append(
            {
                "attainment_pct": float(att),
                "bookings_usd": round(bookings, 2),
                "variable_payout_usd": round(var_pay, 2),
                "total_comp_usd": round(total_payout, 2),
                "effective_commission_pct": round(eff_rate_pct, 2),
            }
        )

    gate_passed = len(issues) == 0
    payload = {
        "plan_name": plan.get("plan_name", "Comp Plan"),
        "quota_to_ote_ratio": quota_ote_ratio,
        "payout_at_100_pct_variable_usd": round(payout_100, 2),
        "target_variable_usd": target_var,
        "gate_passed": gate_passed,
        "issues": issues,
        "schedule": schedule,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Comp Simulator: {payload['plan_name']} | Quota:OTE={quota_ote_ratio}:1 | "
            f"100% Var=${payout_100:,.0f} (target=${target_var:,.0f}) | Valid={gate_passed}"
        )
        for s in schedule:
            print(
                f"  - {s['attainment_pct']:5.0f}% (${s['bookings_usd']:>10,.0f}): "
                f"var=${s['variable_payout_usd']:>9,.0f}, total=${s['total_comp_usd']:>9,.0f} "
                f"({s['effective_commission_pct']:.2f}%)"
            )
        if issues:
            for iss in issues:
                print(f"FAIL: {iss}", file=sys.stderr)

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
