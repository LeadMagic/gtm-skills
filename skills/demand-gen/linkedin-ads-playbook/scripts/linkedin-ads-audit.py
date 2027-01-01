#!/usr/bin/env python3
"""Offline 35-point LinkedIn Ads audit scorer and penetration/frequency calculator."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

SEVERITY_WEIGHTS = {
    "critical": 5,
    "high": 3,
    "medium": 2,
    "low": 1,
}
VALID_STATUSES = {"pass", "fail", "na"}
REQUIRED_COLS = {"item_id", "category", "severity", "status", "notes"}


def load_audit_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValueError(f"Audit CSV file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Audit CSV file is empty: {path}")

    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError("Audit CSV missing header row.")
        headers = {h.strip() for h in reader.fieldnames if h}
        missing = REQUIRED_COLS - headers
        if missing:
            raise ValueError(f"Audit CSV missing required columns: {sorted(missing)}")
        rows = []
        for idx, row in enumerate(reader, start=2):
            cleaned = {k.strip(): (v or "").strip() for k, v in row.items() if k}
            sev = cleaned["severity"].lower()
            st = cleaned["status"].lower()
            if sev not in SEVERITY_WEIGHTS:
                raise ValueError(f"Row {idx}: invalid severity '{cleaned['severity']}'")
            if st not in VALID_STATUSES:
                raise ValueError(f"Row {idx}: invalid status '{cleaned['status']}'")
            cleaned["severity"] = sev
            cleaned["status"] = st
            rows.append(cleaned)

    if not rows:
        raise ValueError("Audit CSV contains zero data rows.")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score a LinkedIn Ads 35-point audit CSV and compute audience penetration & frequency bands."
    )
    parser.add_argument("audit_csv", help="Path to 35-point audit CSV")
    parser.add_argument("--audience-size", type=int, default=None, help="Target audience size (members)")
    parser.add_argument("--reach", type=int, default=None, help="30-day unique reach (members)")
    parser.add_argument("--impressions", type=int, default=None, help="30-day impressions")
    parser.add_argument("--spend", type=float, default=None, help="30-day spend (USD)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any critical audit item fails or frequency > 8.0",
    )
    args = parser.parse_args()

    try:
        rows = load_audit_csv(Path(args.audit_csv))
        for name, val in (
            ("audience-size", args.audience_size),
            ("reach", args.reach),
            ("impressions", args.impressions),
            ("spend", args.spend),
        ):
            if val is not None and val <= 0:
                raise ValueError(f"--{name} must be > 0")
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    earned_weight = 0
    possible_weight = 0
    passed = 0
    failed = 0
    na_count = 0
    critical_failures: list[dict[str, str]] = []
    failures_by_sev = {k: 0 for k in SEVERITY_WEIGHTS}

    for r in rows:
        st = r["status"]
        sev = r["severity"]
        w = SEVERITY_WEIGHTS[sev]
        if st == "na":
            na_count += 1
            continue
        possible_weight += w
        if st == "pass":
            earned_weight += w
            passed += 1
        else:
            failed += 1
            failures_by_sev[sev] += 1
            if sev == "critical":
                critical_failures.append(
                    {"item_id": r["item_id"], "category": r["category"], "notes": r["notes"]}
                )

    score_pct = round((earned_weight / possible_weight) * 100.0, 2) if possible_weight > 0 else 0.0

    delivery_metrics: dict[str, float | str] = {}
    freq_gate_fail = False
    if args.audience_size and args.reach:
        penetration = args.reach / args.audience_size
        delivery_metrics["penetration_pct"] = round(penetration * 100.0, 2)
        if penetration < 0.15:
            delivery_metrics["penetration_band"] = "under_penetrated (<15%)"
        elif penetration <= 0.60:
            delivery_metrics["penetration_band"] = "healthy (15-60%)"
        else:
            delivery_metrics["penetration_band"] = "saturated (>60%)"

    if args.impressions and args.reach:
        freq = args.impressions / args.reach
        delivery_metrics["frequency"] = round(freq, 2)
        if freq < 2.0:
            delivery_metrics["frequency_band"] = "low (<2.0x)"
        elif freq <= 8.0:
            delivery_metrics["frequency_band"] = "optimal (2.0-8.0x)"
        else:
            delivery_metrics["frequency_band"] = "fatigued (>8.0x)"
            freq_gate_fail = True

    if args.spend and args.impressions:
        delivery_metrics["cpm_usd"] = round((args.spend / args.impressions) * 1000.0, 2)

    gate_passed = (len(critical_failures) == 0) and (not freq_gate_fail)

    payload = {
        "total_items": len(rows),
        "applicable_items": passed + failed,
        "passed": passed,
        "failed": failed,
        "na": na_count,
        "weighted_score_pct": score_pct,
        "failures_by_severity": failures_by_sev,
        "critical_failures": critical_failures,
        "delivery_metrics": delivery_metrics,
        "gate_passed": gate_passed,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"LinkedIn Ads Audit: {score_pct:.2f}% ({passed}/{passed + failed} passed, {na_count} N/A)")
        print(f"Failures by severity: {failures_by_sev}")
        if delivery_metrics:
            print(f"Delivery metrics: {delivery_metrics}")
        if critical_failures:
            print("Critical Failures:")
            for cf in critical_failures:
                print(f"  - [{cf['item_id']}] {cf['category']}: {cf['notes']}")

    if args.strict and not gate_passed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
