#!/usr/bin/env python3
"""Analyze weekly ad creative metrics for CTR decay, CPM creep, and frequency-driven fatigue."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_COLS = {"ad_id", "week", "impressions", "clicks", "spend", "conversions", "frequency"}


def load_metrics(path: Path) -> dict[str, list[dict]]:
    if not path.is_file():
        raise ValueError(f"Creative metrics CSV not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Creative metrics CSV is empty: {path}")

    grouped: dict[str, list[dict]] = defaultdict(list)
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError("Creative metrics CSV missing header row.")
        headers = {h.strip() for h in reader.fieldnames if h}
        missing = REQUIRED_COLS - headers
        if missing:
            raise ValueError(f"Creative metrics CSV missing required columns: {sorted(missing)}")

        row_count = 0
        for idx, row in enumerate(reader, start=2):
            row_count += 1
            ad_id = (row.get("ad_id") or "").strip()
            week_raw = (row.get("week") or "").strip()
            if not ad_id or not week_raw:
                raise ValueError(f"Row {idx}: missing ad_id or week.")
            try:
                impr = int((row.get("impressions") or "").strip())
                clicks = int((row.get("clicks") or "").strip())
                spend = float((row.get("spend") or "").strip())
                conv = float((row.get("conversions") or "").strip())
                freq = float((row.get("frequency") or "").strip())
            except ValueError as exc:
                raise ValueError(f"Row {idx} ({ad_id}): invalid numeric value: {exc}") from exc

            if impr <= 0 or clicks < 0 or spend < 0 or conv < 0 or freq < 0:
                raise ValueError(f"Row {idx} ({ad_id}): metrics out of valid range.")

            grouped[ad_id].append(
                {
                    "week": week_raw,
                    "impressions": impr,
                    "clicks": clicks,
                    "spend": spend,
                    "conversions": conv,
                    "frequency": freq,
                    "ctr": clicks / impr,
                    "cpm": (spend / impr) * 1000.0,
                }
            )

    if row_count == 0:
        raise ValueError("Creative metrics CSV has zero data rows.")
    return grouped


def classify_ad(ad_id: str, weeks: list[dict]) -> dict:
    weeks_sorted = sorted(weeks, key=lambda w: w["week"])
    first = weeks_sorted[0]
    last = weeks_sorted[-1]

    ctr_first = first["ctr"]
    ctr_last = last["ctr"]
    ctr_change_pct = ((ctr_last - ctr_first) / ctr_first * 100.0) if ctr_first > 0 else 0.0

    cpm_first = first["cpm"]
    cpm_last = last["cpm"]
    cpm_creep_pct = ((cpm_last - cpm_first) / cpm_first * 100.0) if cpm_first > 0 else 0.0

    freq_first = first["frequency"]
    freq_last = last["frequency"]
    freq_climb = freq_last - freq_first

    if (freq_last >= 8.0 and ctr_change_pct <= -35.0) or (ctr_change_pct <= -45.0 and cpm_creep_pct >= 30.0):
        verdict = "kill"
    elif (freq_last >= 5.0 and ctr_change_pct <= -25.0) or ctr_change_pct <= -30.0:
        verdict = "fatigued"
    elif freq_last >= 3.5 or ctr_change_pct <= -15.0 or cpm_creep_pct >= 20.0:
        verdict = "monitor"
    else:
        verdict = "fresh"

    return {
        "ad_id": ad_id,
        "weeks_observed": len(weeks_sorted),
        "ctr_first_pct": round(ctr_first * 100.0, 2),
        "ctr_last_pct": round(ctr_last * 100.0, 2),
        "ctr_change_pct": round(ctr_change_pct, 2),
        "cpm_first_usd": round(cpm_first, 2),
        "cpm_last_usd": round(cpm_last, 2),
        "cpm_creep_pct": round(cpm_creep_pct, 2),
        "frequency_first": round(freq_first, 2),
        "frequency_last": round(freq_last, 2),
        "frequency_climb": round(freq_climb, 2),
        "verdict": verdict,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analyze weekly ad metrics for CTR decay, CPM creep, and frequency fatigue."
    )
    parser.add_argument("metrics_csv", help="Path to weekly ad creative metrics CSV")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any ad is classified as 'fatigued' or 'kill'",
    )
    args = parser.parse_args()

    try:
        grouped = load_metrics(Path(args.metrics_csv))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    reports = [classify_ad(ad_id, weeks) for ad_id, weeks in sorted(grouped.items())]
    actionable = [r for r in reports if r["verdict"] in ("fatigued", "kill")]

    payload = {
        "ads_analyzed": len(reports),
        "needs_rotation_count": len(actionable),
        "ads": reports,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Creative Fatigue Analyzer ({len(reports)} ads)")
        print("-" * 92)
        print(
            f"{'Ad ID':<18} {'Weeks':>5} {'CTR 1st->Last':>15} {'CTR Chg':>9} "
            f"{'CPM Creep':>10} {'Freq':>7} {'Verdict':>10}"
        )
        for r in reports:
            ctr_span = f"{r['ctr_first_pct']:.2f}%->{r['ctr_last_pct']:.2f}%"
            print(
                f"{r['ad_id']:<18} {r['weeks_observed']:>5} {ctr_span:>15} "
                f"{r['ctr_change_pct']:>+8.1f}% {r['cpm_creep_pct']:>+9.1f}% "
                f"{r['frequency_last']:>7.2f} {r['verdict'].upper():>10}"
            )

    if args.strict and actionable:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
