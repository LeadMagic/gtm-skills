#!/usr/bin/env python3
"""Two-pass deterministic ICP account scorer with hard exclusions and count reconciliation."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = {
    "account_id",
    "account_name",
    "industry",
    "employees",
    "competitor_lock_in",
    "firmographic_score",
    "technographic_score",
    "behavioral_score",
    "intent_score",
}


def parse_args() -> argparse.Namespace:
    default_weights = Path(__file__).resolve().parent.parent / "assets" / "icp-weights.example.json"
    parser = argparse.ArgumentParser(description="Two-pass ICP account scorer (Pass 1 exclusions, Pass 2 weighted tiering).")
    parser.add_argument("accounts_csv", help="Path to account-scoring-input.csv")
    parser.add_argument("--weights", default=str(default_weights), help="Path to icp-weights JSON")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    csv_path = Path(args.accounts_csv)
    weights_path = Path(args.weights)

    if not csv_path.is_file():
        print(f"Error: accounts CSV not found: {csv_path}", file=sys.stderr)
        return 2
    if not weights_path.is_file():
        print(f"Error: weights JSON not found: {weights_path}", file=sys.stderr)
        return 2

    try:
        w_data = json.loads(weights_path.read_text(encoding="utf-8"))
        weights = w_data["weights"]
        thresholds = w_data["tier_thresholds"]
        exclusions = w_data["hard_exclusions"]
        weight_sum = round(
            float(weights["firmographic"])
            + float(weights["technographic"])
            + float(weights["behavioral"])
            + float(weights["intent"]),
            6,
        )
    except (KeyError, TypeError, ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"Error loading weights JSON: {exc}", file=sys.stderr)
        return 2

    if abs(weight_sum - 1.0) > 0.001:
        print(f"FAIL: ICP weights sum to {weight_sum}, expected 1.0", file=sys.stderr)
        return 1

    try:
        raw = csv_path.read_text(encoding="utf-8")
        if not raw.strip():
            raise ValueError("Accounts CSV is empty")
        reader = csv.DictReader(raw.splitlines())
        if not reader.fieldnames or not REQUIRED_COLS.issubset(set(reader.fieldnames)):
            missing = sorted(REQUIRED_COLS - set(reader.fieldnames or []))
            raise ValueError(f"Accounts CSV missing columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError("Accounts CSV contains no data rows")
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    min_emp = int(exclusions.get("min_employees", 0))
    excl_ind = {i.strip().lower() for i in exclusions.get("excluded_industries", [])}
    excl_comp = bool(exclusions.get("exclude_competitor_lock_in", True))

    t1_min = float(thresholds.get("tier_1_min", 80))
    t2_min = float(thresholds.get("tier_2_min", 60))

    counts = {"Tier 1": 0, "Tier 2": 0, "Tier 3": 0, "Excluded": 0}
    scored = []

    for idx, row in enumerate(rows, start=2):
        aid = (row.get("account_id") or "").strip()
        name = (row.get("account_name") or "").strip()
        ind = (row.get("industry") or "").strip()
        if not aid or not name:
            print(f"Error: row {idx} missing account_id or account_name", file=sys.stderr)
            return 2

        try:
            emp = int(row["employees"])
            comp_lock = row["competitor_lock_in"].strip().lower() == "true"
            f_s = float(row["firmographic_score"])
            t_s = float(row["technographic_score"])
            b_s = float(row["behavioral_score"])
            i_s = float(row["intent_score"])
        except (ValueError, KeyError) as exc:
            print(f"Error: invalid numeric field in row {idx} ({aid}): {exc}", file=sys.stderr)
            return 2

        # Pass 1: Hard Exclusions
        reason = None
        if emp < min_emp:
            reason = f"BELOW_MIN_EMPLOYEES (<{min_emp})"
        elif ind.lower() in excl_ind:
            reason = f"EXCLUDED_INDUSTRY ({ind})"
        elif excl_comp and comp_lock:
            reason = "COMPETITOR_LOCK_IN"

        if reason:
            counts["Excluded"] += 1
            scored.append({
                "account_id": aid,
                "account_name": name,
                "composite_score": 0.0,
                "tier": "Excluded",
                "reason_code": reason,
            })
            continue

        # Pass 2: Weighted Scoring
        composite = round(
            f_s * float(weights["firmographic"])
            + t_s * float(weights["technographic"])
            + b_s * float(weights["behavioral"])
            + i_s * float(weights["intent"]),
            2,
        )
        if composite >= t1_min:
            tier = "Tier 1"
        elif composite >= t2_min:
            tier = "Tier 2"
        else:
            tier = "Tier 3"

        counts[tier] += 1
        scored.append({
            "account_id": aid,
            "account_name": name,
            "composite_score": composite,
            "tier": tier,
            "reason_code": "QUALIFIED",
        })

    total_rows = len(rows)
    reconciled = sum(counts.values()) == total_rows

    result = {
        "total_rows": total_rows,
        "weight_sum": weight_sum,
        "reconciled": reconciled,
        "counts": counts,
        "accounts": scored,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"ICP Account Scorer | Rows: {total_rows} | Reconciled: {reconciled} | Weights: {weight_sum}")
        print(f"  Summary: {counts}")
        for a in scored:
            print(f"  - {a['account_id']} ({a['account_name']}): {a['composite_score']} -> {a['tier']} [{a['reason_code']}]")

    return 0 if reconciled else 1


if __name__ == "__main__":
    raise SystemExit(main())
