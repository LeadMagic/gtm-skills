#!/usr/bin/env python3
"""Compute cross-platform paid media blended CAC, break-even ROAS, and -20%/base/+30% scenarios."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = {"channel", "monthly_spend", "cpc", "lp_cvr", "sql_rate", "win_rate", "acv", "gross_margin"}


def load_channels(path: Path) -> list[dict[str, float | str]]:
    if not path.is_file():
        raise ValueError(f"Channel CSV file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Channel CSV file is empty: {path}")

    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError("Channel CSV missing header row.")
        headers = {h.strip() for h in reader.fieldnames if h}
        missing = REQUIRED_COLS - headers
        if missing:
            raise ValueError(f"Channel CSV missing required columns: {sorted(missing)}")

        channels: list[dict[str, float | str]] = []
        for idx, row in enumerate(reader, start=2):
            ch_name = (row.get("channel") or "").strip()
            if not ch_name:
                raise ValueError(f"Row {idx}: missing channel name.")
            entry: dict[str, float | str] = {"channel": ch_name}
            for col in REQUIRED_COLS - {"channel"}:
                try:
                    val = float((row.get(col) or "").strip())
                except ValueError as exc:
                    raise ValueError(f"Row {idx} ({ch_name}): '{col}' must be numeric.") from exc
                entry[col] = val

            if entry["monthly_spend"] <= 0 or entry["cpc"] <= 0 or entry["acv"] <= 0:
                raise ValueError(f"Row {idx} ({ch_name}): monthly_spend, cpc, and acv must be > 0.")
            for rate_col in ("lp_cvr", "sql_rate", "win_rate", "gross_margin"):
                if not (0 < float(entry[rate_col]) <= 1):
                    raise ValueError(f"Row {idx} ({ch_name}): {rate_col} must be in (0, 1].")
            channels.append(entry)

    if not channels:
        raise ValueError("Channel CSV contains zero rows.")
    return channels


def compute_scenario(name: str, factor: float, channels: list[dict[str, float | str]]) -> dict:
    total_spend = 0.0
    total_leads = 0.0
    total_sqls = 0.0
    total_deals = 0.0
    total_arr = 0.0
    total_gp = 0.0

    for ch in channels:
        spend = float(ch["monthly_spend"]) * factor
        clicks = spend / float(ch["cpc"])
        leads = clicks * float(ch["lp_cvr"])
        sqls = leads * float(ch["sql_rate"])
        deals = sqls * float(ch["win_rate"])
        arr = deals * float(ch["acv"])
        gp = arr * float(ch["gross_margin"])

        total_spend += spend
        total_leads += leads
        total_sqls += sqls
        total_deals += deals
        total_arr += arr
        total_gp += gp

    blended_cac = total_spend / total_deals if total_deals > 0 else 0.0
    gross_roas = total_arr / total_spend if total_spend > 0 else 0.0
    margin_roas = total_gp / total_spend if total_spend > 0 else 0.0
    weighted_margin = total_gp / total_arr if total_arr > 0 else 0.0
    break_even_gross_roas = 1.0 / weighted_margin if weighted_margin > 0 else 0.0

    return {
        "scenario": name,
        "budget_factor": factor,
        "total_spend": round(total_spend, 2),
        "leads": round(total_leads, 2),
        "sqls": round(total_sqls, 2),
        "won_deals": round(total_deals, 2),
        "won_arr": round(total_arr, 2),
        "gross_profit": round(total_gp, 2),
        "blended_cac": round(blended_cac, 2),
        "gross_roas": round(gross_roas, 2),
        "margin_adjusted_roas": round(margin_roas, 2),
        "break_even_gross_roas": round(break_even_gross_roas, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute cross-platform blended CAC, break-even ROAS, and -20%/base/+30% scenarios."
    )
    parser.add_argument("channels_csv", help="Path to channel budget & funnel CSV")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if base margin-adjusted ROAS < 1.0",
    )
    args = parser.parse_args()

    try:
        channels = load_channels(Path(args.channels_csv))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    scenarios = [
        compute_scenario("conservative_-20pct", 0.80, channels),
        compute_scenario("base", 1.00, channels),
        compute_scenario("scale_+30pct", 1.30, channels),
    ]
    base = scenarios[1]
    gate_passed = base["margin_adjusted_roas"] >= 1.0

    payload = {
        "channels_count": len(channels),
        "scenarios": scenarios,
        "gate_passed": gate_passed,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Cross-Platform Paid Media Scenarios ({len(channels)} channels) | "
            f"Break-Even Gross ROAS: {base['break_even_gross_roas']:.2f}x"
        )
        print("-" * 102)
        print(
            f"{'Scenario':<20} {'Spend':>11} {'Leads':>7} {'SQLs':>7} {'Deals':>7} "
            f"{'Won ARR':>12} {'Blended CAC':>12} {'Gross ROAS':>11} {'Margin ROAS':>12}"
        )
        for s in scenarios:
            print(
                f"{s['scenario']:<20} ${s['total_spend']:>10,.2f} {s['leads']:>7,.1f} "
                f"{s['sqls']:>7,.1f} {s['won_deals']:>7,.2f} ${s['won_arr']:>11,.2f} "
                f"${s['blended_cac']:>11,.2f} {s['gross_roas']:>10.2f}x {s['margin_adjusted_roas']:>11.2f}x"
            )

    if args.strict and not gate_passed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
