#!/usr/bin/env python3
"""Validate 7/14/30/90-day retargeting pool sizes, overlap, exclusions, and weekly frequency."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

PLATFORM_MIN_POOL = {
    "linkedin": 300,
    "meta": 100,
    "google": 1000,
    "tiktok": 1000,
}
REQUIRED_COLS = {"platform", "window_days", "pool_size", "weekly_budget_usd", "cpm_usd", "overlap_pct", "exclusions_configured"}


def parse_bool(val: str) -> bool:
    v = val.strip().lower()
    if v in ("true", "yes", "1", "y"):
        return True
    if v in ("false", "no", "0", "n"):
        return False
    raise ValueError(f"Invalid boolean value: {val!r}")


def load_pools(path: Path) -> list[dict]:
    if not path.is_file():
        raise ValueError(f"Pool CSV not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Pool CSV is empty: {path}")

    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError("Pool CSV missing header row.")
        headers = {h.strip() for h in reader.fieldnames if h}
        missing = REQUIRED_COLS - headers
        if missing:
            raise ValueError(f"Pool CSV missing required columns: {sorted(missing)}")

        rows = []
        for idx, row in enumerate(reader, start=2):
            plat = (row.get("platform") or "").strip().lower()
            if plat not in PLATFORM_MIN_POOL:
                raise ValueError(f"Row {idx}: unsupported platform '{plat}' (allowed: {sorted(PLATFORM_MIN_POOL)})")
            try:
                win = int((row.get("window_days") or "").strip())
                pool = int((row.get("pool_size") or "").strip())
                budget = float((row.get("weekly_budget_usd") or "").strip())
                cpm = float((row.get("cpm_usd") or "").strip())
                overlap = float((row.get("overlap_pct") or "").strip())
                excl = parse_bool(row.get("exclusions_configured") or "")
            except ValueError as exc:
                raise ValueError(f"Row {idx} ({plat}): invalid value: {exc}") from exc

            if win <= 0 or pool < 0 or budget <= 0 or cpm <= 0 or not (0 <= overlap <= 100):
                raise ValueError(f"Row {idx} ({plat}): numeric values out of valid range.")

            rows.append(
                {
                    "platform": plat,
                    "window_days": win,
                    "pool_size": pool,
                    "weekly_budget_usd": budget,
                    "cpm_usd": cpm,
                    "overlap_pct": overlap,
                    "exclusions_configured": excl,
                }
            )

    if not rows:
        raise ValueError("Pool CSV has zero data rows.")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate 7/14/30/90-day retargeting pool sizes, overlap, exclusions, and weekly frequency."
    )
    parser.add_argument("pool_csv", help="Path to retargeting pool matrix CSV")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    try:
        rows = load_pools(Path(args.pool_csv))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    results = []
    failures: list[str] = []

    for r in rows:
        plat = r["platform"]
        min_pool = PLATFORM_MIN_POOL[plat]
        weekly_impr = (r["weekly_budget_usd"] / r["cpm_usd"]) * 1000.0
        est_freq = weekly_impr / r["pool_size"] if r["pool_size"] > 0 else float("inf")
        issues: list[str] = []

        if r["pool_size"] < min_pool:
            issues.append(f"pool_size {r['pool_size']} < {plat} minimum {min_pool}")
        if not r["exclusions_configured"]:
            issues.append("exclusions_configured is false (customers/converters not excluded)")
        if r["overlap_pct"] > 25.0:
            issues.append(f"overlap_pct {r['overlap_pct']}% exceeds 25% cap")
        if est_freq > 5.0:
            issues.append(f"estimated weekly frequency {est_freq:.2f}x exceeds 5.0x cap")

        if issues:
            for iss in issues:
                failures.append(f"{plat} {r['window_days']}d: {iss}")

        results.append(
            {
                **r,
                "platform_minimum": min_pool,
                "weekly_impressions": round(weekly_impr, 1),
                "est_weekly_frequency": round(est_freq, 2) if est_freq != float("inf") else None,
                "status": "pass" if not issues else "fail",
                "issues": issues,
            }
        )

    payload = {
        "pools_checked": len(results),
        "all_passed": len(failures) == 0,
        "failures": failures,
        "pools": results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Retargeting Window Planner ({len(results)} pools)")
        print("-" * 88)
        for p in results:
            freq_str = f"{p['est_weekly_frequency']:.2f}x/wk" if p["est_weekly_frequency"] is not None else "inf"
            print(
                f"{p['platform']:<10} {p['window_days']:>2}d | pool={p['pool_size']:>6} (min {p['platform_minimum']:>4}) | "
                f"overlap={p['overlap_pct']:>4.1f}% | freq={freq_str:<8} | {p['status'].upper()}"
            )
        if failures:
            print("\nFailures:")
            for f in failures:
                print(f"  - {f}")

    return 0 if payload["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
