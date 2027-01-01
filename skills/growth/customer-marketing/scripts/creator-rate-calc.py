#!/usr/bin/env python3
"""Calculate outlier-resistant B2B creator offer bands and implied max CAC."""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

REQUIRED_COLS = (
    "creator_handle",
    "channel",
    "median_impressions",
    "recent_engagement_rates_pct",
    "target_cpm_usd",
    "expected_conversions",
    "max_target_cac_usd",
)


def parse_pos_float(raw: str, field: str, row_num: int) -> float:
    try:
        val = float((raw or "").strip().replace(",", "").replace("$", ""))
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid number for {field}: {raw!r}") from exc
    if val <= 0:
        raise ValueError(f"Row {row_num}: {field} must be > 0 (got {val})")
    return val


def parse_rates(raw: str, row_num: int) -> list[float]:
    parts = [p.strip() for p in (raw or "").split(";") if p.strip()]
    if len(parts) < 3:
        raise ValueError(f"Row {row_num}: need >=3 semicolon-separated engagement rates for median")
    rates: list[float] = []
    for p in parts:
        try:
            r = float(p)
        except ValueError as exc:
            raise ValueError(f"Row {row_num}: invalid engagement rate {p!r}") from exc
        if r < 0 or r > 100:
            raise ValueError(f"Row {row_num}: engagement rate {r} out of [0, 100]")
        rates.append(r)
    return rates


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute outlier-resistant median ER, offer bands (initial/target/max), and implied CAC."
    )
    parser.add_argument("csv_path", help="Path to creator-rate-card.csv")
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

        results: list[dict[str, object]] = []
        cac_breaches: list[str] = []

        for idx, row in enumerate(rows, start=2):
            handle = (row.get("creator_handle") or "").strip()
            channel = (row.get("channel") or "").strip()
            if not handle or not channel:
                raise ValueError(f"Row {idx}: missing creator_handle or channel")
            impressions = parse_pos_float(row.get("median_impressions", ""), "median_impressions", idx)
            rates = parse_rates(row.get("recent_engagement_rates_pct", ""), idx)
            target_cpm = parse_pos_float(row.get("target_cpm_usd", ""), "target_cpm_usd", idx)
            exp_conv = parse_pos_float(row.get("expected_conversions", ""), "expected_conversions", idx)
            max_cac = parse_pos_float(row.get("max_target_cac_usd", ""), "max_target_cac_usd", idx)

            median_er = round(statistics.median(rates), 2)
            mean_er = round(statistics.mean(rates), 2)

            cpm_anchor = (impressions / 1000.0) * target_cpm
            er_multiplier = 1.25 if median_er >= 4.0 else (1.0 if median_er >= 2.0 else 0.75)
            engagement_implied = cpm_anchor * er_multiplier

            low_band = min(cpm_anchor, engagement_implied)
            target_rate = (cpm_anchor + engagement_implied) / 2.0
            initial_offer = round(low_band * 0.85, 2)
            target_offer = round(target_rate, 2)
            cac_ceiling_budget = exp_conv * max_cac
            max_offer = round(min(target_rate * 1.15, cac_ceiling_budget), 2)
            implied_cac_at_target = round(target_offer / exp_conv, 2)
            within_cac = implied_cac_at_target <= max_cac
            if not within_cac:
                cac_breaches.append(
                    f"{handle}: target implied CAC ${implied_cac_at_target:.2f} > max ${max_cac:.2f}"
                )

            results.append(
                {
                    "creator_handle": handle,
                    "channel": channel,
                    "median_engagement_rate_pct": median_er,
                    "mean_engagement_rate_pct": mean_er,
                    "cpm_anchor_usd": round(cpm_anchor, 2),
                    "engagement_implied_usd": round(engagement_implied, 2),
                    "offer_band_usd": {
                        "initial": initial_offer,
                        "target": target_offer,
                        "max": max_offer,
                    },
                    "implied_max_cac_usd": round(max_offer / exp_conv, 2),
                    "implied_target_cac_usd": implied_cac_at_target,
                    "max_target_cac_usd": max_cac,
                    "within_cac_guardrail": within_cac,
                }
            )
    except (csv.Error, ValueError) as exc:
        print(f"Error: malformed CSV input: {exc}", file=sys.stderr)
        return 2

    gate_passed = len(cac_breaches) == 0
    payload = {
        "creators_evaluated": len(results),
        "all_within_cac_guardrail": gate_passed,
        "cac_breaches": cac_breaches,
        "creators": results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Creator Rate Card ({len(results)} creators | All within CAC={gate_passed})")
        for c in results:
            ob = c["offer_band_usd"]
            print(
                f"  - {c['creator_handle']} ({c['channel']}): median_er={c['median_engagement_rate_pct']}% "
                f"(mean={c['mean_engagement_rate_pct']}%), offer=[${ob['initial']:,.0f} / "
                f"${ob['target']:,.0f} / ${ob['max']:,.0f}], target_CAC=${c['implied_target_cac_usd']:,.0f}"
            )
        if cac_breaches:
            for b in cac_breaches:
                print(f"FAIL: {b}", file=sys.stderr)

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
