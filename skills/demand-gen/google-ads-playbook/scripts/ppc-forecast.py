#!/usr/bin/env python3
"""Offline PPC unit-economics and 3-scenario forecaster for Google Ads."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

DAYS_PER_MONTH = 30.44
REQUIRED_FIELDS = ("monthly_budget", "cpc", "ctr", "lp_cvr", "sql_rate", "win_rate", "acv")


def parse_input(path: Path) -> dict[str, float]:
    if not path.is_file():
        raise ValueError(f"Input file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Input file is empty: {path}")

    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
        if not rows:
            raise ValueError("CSV input has no data rows.")
        data = {k.strip(): v.strip() for k, v in rows[0].items() if k}
    else:
        try:
            loaded = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Malformed JSON input: {exc}") from exc
        if not isinstance(loaded, dict):
            raise ValueError("JSON input must be an object.")
        data = loaded

    parsed: dict[str, float] = {}
    for field in REQUIRED_FIELDS:
        if field not in data or data[field] in (None, ""):
            raise ValueError(f"Missing required field: {field}")
        try:
            parsed[field] = float(data[field])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Field '{field}' must be numeric: {data[field]!r}") from exc

    if "target_cpa" in data and data["target_cpa"] not in (None, ""):
        try:
            parsed["target_cpa"] = float(data["target_cpa"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Field 'target_cpa' must be numeric: {data['target_cpa']!r}") from exc

    if parsed["monthly_budget"] <= 0:
        raise ValueError("monthly_budget must be > 0")
    if parsed["cpc"] <= 0:
        raise ValueError("cpc must be > 0")
    if not (0 < parsed["ctr"] <= 1):
        raise ValueError("ctr must be in (0, 1]")
    if not (0 < parsed["lp_cvr"] <= 1):
        raise ValueError("lp_cvr must be in (0, 1]")
    if not (0 < parsed["sql_rate"] <= 1):
        raise ValueError("sql_rate must be in (0, 1]")
    if not (0 < parsed["win_rate"] <= 1):
        raise ValueError("win_rate must be in (0, 1]")
    if parsed["acv"] <= 0:
        raise ValueError("acv must be > 0")
    if "target_cpa" in parsed and parsed["target_cpa"] <= 0:
        raise ValueError("target_cpa must be > 0")

    return parsed


def compute_scenario(name: str, factor: float, params: dict[str, float]) -> dict[str, float | str]:
    spend = params["monthly_budget"] * factor
    daily_budget = spend / DAYS_PER_MONTH
    clicks = spend / params["cpc"]
    impressions = clicks / params["ctr"]
    leads = clicks * params["lp_cvr"]
    sqls = leads * params["sql_rate"]
    won_deals = sqls * params["win_rate"]
    pipeline_arr = sqls * params["acv"]
    won_arr = won_deals * params["acv"]
    cpl = spend / leads if leads > 0 else 0.0
    cost_per_sql = spend / sqls if sqls > 0 else 0.0
    cac = spend / won_deals if won_deals > 0 else 0.0
    roas = won_arr / spend if spend > 0 else 0.0

    return {
        "scenario": name,
        "budget_factor": factor,
        "monthly_budget": round(spend, 2),
        "daily_budget": round(daily_budget, 2),
        "impressions": round(impressions, 1),
        "clicks": round(clicks, 1),
        "leads": round(leads, 2),
        "sqls": round(sqls, 2),
        "won_deals": round(won_deals, 2),
        "pipeline_arr": round(pipeline_arr, 2),
        "won_arr": round(won_arr, 2),
        "cpl": round(cpl, 2),
        "cost_per_sql": round(cost_per_sql, 2),
        "cac": round(cac, 2),
        "roas": round(roas, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute Google Ads PPC funnel metrics, break-even thresholds, and 3-scenario forecast (-20%, base, +30%)."
    )
    parser.add_argument("input_file", help="Path to JSON or CSV input file")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of human-readable table")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if base ROAS < 1.0 or base CPL exceeds target_cpa",
    )
    args = parser.parse_args()

    try:
        params = parse_input(Path(args.input_file))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    break_even_cpc = params["lp_cvr"] * params["sql_rate"] * params["win_rate"] * params["acv"]
    denom = params["sql_rate"] * params["win_rate"] * params["acv"]
    break_even_cvr = params["cpc"] / denom if denom > 0 else 0.0

    scenarios = [
        compute_scenario("conservative_-20pct", 0.80, params),
        compute_scenario("base", 1.00, params),
        compute_scenario("scale_+30pct", 1.30, params),
    ]
    base = scenarios[1]

    gate_failures: list[str] = []
    if base["roas"] < 1.0:
        gate_failures.append(f"Base ROAS {base['roas']}x is below 1.0x break-even.")
    if "target_cpa" in params and base["cpl"] > params["target_cpa"]:
        gate_failures.append(
            f"Base CPL ${base['cpl']:.2f} exceeds target_cpa ${params['target_cpa']:.2f}."
        )

    payload = {
        "days_per_month": DAYS_PER_MONTH,
        "inputs": params,
        "break_even": {
            "break_even_cpc": round(break_even_cpc, 2),
            "break_even_lp_cvr": round(break_even_cvr, 4),
        },
        "scenarios": scenarios,
        "gate_passed": len(gate_failures) == 0,
        "gate_failures": gate_failures,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Google Ads PPC Forecast ({DAYS_PER_MONTH} days/month)")
        print(
            f"Break-Even CPC: ${payload['break_even']['break_even_cpc']:.2f} | "
            f"Break-Even LP CVR: {payload['break_even']['break_even_lp_cvr']*100:.2f}%"
        )
        print("-" * 96)
        print(
            f"{'Scenario':<20} {'Spend':>10} {'Daily':>8} {'Clicks':>8} {'Leads':>7} "
            f"{'SQLs':>7} {'Deals':>6} {'Won ARR':>11} {'CAC':>9} {'ROAS':>6}"
        )
        for s in scenarios:
            print(
                f"{s['scenario']:<20} ${s['monthly_budget']:>9,.2f} ${s['daily_budget']:>7,.2f} "
                f"{s['clicks']:>8,.1f} {s['leads']:>7,.1f} {s['sqls']:>7,.1f} "
                f"{s['won_deals']:>6,.2f} ${s['won_arr']:>10,.2f} ${s['cac']:>8,.2f} {s['roas']:>5.2f}x"
            )
        if gate_failures:
            print("\nGate Warnings:")
            for msg in gate_failures:
                print(f"  - {msg}")

    if args.strict and gate_failures:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
