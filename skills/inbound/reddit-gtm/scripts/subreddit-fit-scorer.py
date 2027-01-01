#!/usr/bin/env python3
"""Score candidate subreddits for ethical B2B Reddit GTM fit (Go / Caution / Skip)."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = (
    "subreddit",
    "icp_density",
    "weekly_active_threads",
    "mod_promo_friction",
    "llm_citation_visibility",
)


def normalize_threads(count: int) -> int:
    if count >= 15:
        return 5
    if count >= 10:
        return 4
    if count >= 5:
        return 3
    if count >= 2:
        return 2
    return 1


def parse_bounded_int(raw: str, field: str, low: int, high: int, row_num: int) -> int:
    try:
        val = int(float(raw.strip()))
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"Row {row_num}: invalid integer for {field}: {raw!r}") from exc
    if val < low or val > high:
        raise ValueError(f"Row {row_num}: {field}={val} out of range [{low}, {high}]")
    return val


def classify_subreddit(icp: int, threads: int, friction: int, citation: int) -> tuple[float, str, str]:
    vol_score = normalize_threads(threads)
    tolerance = 6 - friction  # friction 1 -> tolerance 5; friction 5 -> tolerance 1
    fit_score = round(0.35 * icp + 0.25 * vol_score + 0.20 * tolerance + 0.20 * citation, 2)

    if icp <= 2 or fit_score < 2.60:
        tier = "Skip"
        reason = "Low ICP density or composite score below 2.60"
    elif friction == 5 or fit_score < 3.60:
        tier = "Caution"
        reason = (
            "Max mod self-promo friction (5/5): zero-link educational replies only"
            if friction == 5
            else "Moderate composite fit (2.60-3.59): selective engagement only"
        )
    else:
        tier = "Go"
        reason = "Strong ICP density, active thread volume, and manageable mod rules"
    return fit_score, tier, reason


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score subreddits from CSV into Go / Caution / Skip tiers."
    )
    parser.add_argument("csv_path", help="Path to subreddit vetting CSV")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--min-go",
        type=int,
        default=1,
        help="Minimum number of Go-tier subreddits required to pass domain gate (default: 1)",
    )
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
        missing_cols = [c for c in REQUIRED_COLS if c not in reader.fieldnames]
        if missing_cols:
            print(f"Error: missing required CSV columns: {', '.join(missing_cols)}", file=sys.stderr)
            return 2

        rows = list(reader)
        if not rows:
            print("Error: CSV contains header only and 0 data rows.", file=sys.stderr)
            return 2

        scored: list[dict[str, object]] = []
        counts = {"Go": 0, "Caution": 0, "Skip": 0}
        for idx, row in enumerate(rows, start=2):
            sub = (row.get("subreddit") or "").strip()
            if not sub:
                raise ValueError(f"Row {idx}: empty subreddit name")
            icp = parse_bounded_int(row.get("icp_density", ""), "icp_density", 1, 5, idx)
            threads = parse_bounded_int(
                row.get("weekly_active_threads", ""), "weekly_active_threads", 0, 10000, idx
            )
            friction = parse_bounded_int(
                row.get("mod_promo_friction", ""), "mod_promo_friction", 1, 5, idx
            )
            citation = parse_bounded_int(
                row.get("llm_citation_visibility", ""), "llm_citation_visibility", 1, 5, idx
            )
            fit_score, tier, reason = classify_subreddit(icp, threads, friction, citation)
            counts[tier] += 1
            scored.append(
                {
                    "subreddit": sub,
                    "icp_density": icp,
                    "weekly_active_threads": threads,
                    "mod_promo_friction": friction,
                    "llm_citation_visibility": citation,
                    "fit_score": fit_score,
                    "tier": tier,
                    "rationale": reason,
                }
            )
    except (csv.Error, ValueError) as exc:
        print(f"Error: malformed CSV input: {exc}", file=sys.stderr)
        return 2

    total_rows = len(scored)
    reconciled = counts["Go"] + counts["Caution"] + counts["Skip"] == total_rows
    gate_passed = reconciled and counts["Go"] >= args.min_go

    payload = {
        "input_rows": total_rows,
        "tier_counts": counts,
        "reconciled": reconciled,
        "min_go_required": args.min_go,
        "gate_passed": gate_passed,
        "subreddits": sorted(scored, key=lambda r: float(r["fit_score"]), reverse=True),
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Subreddit Fit Report ({total_rows} rows | Go={counts['Go']}, Caution={counts['Caution']}, Skip={counts['Skip']})")
        for item in payload["subreddits"]:
            print(
                f"  - {item['subreddit']}: score={item['fit_score']:.2f} "
                f"tier={item['tier']} ({item['rationale']})"
            )
        if not gate_passed:
            print(
                f"FAIL: found {counts['Go']} Go-tier subreddits (< {args.min_go} required).",
                file=sys.stderr,
            )

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
