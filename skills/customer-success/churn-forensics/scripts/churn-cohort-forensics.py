#!/usr/bin/env python3
"""Compute cohort logo retention, GRR, NRR, validate revenue bridge, and emit churn-reason Pareto."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_COLS = {
    "account_id",
    "cohort_channel",
    "sales_rep",
    "discount_band",
    "onboarding_cohort",
    "contract_term",
    "begin_arr",
    "expansion_arr",
    "contraction_arr",
    "churn_arr",
    "end_arr",
    "normalized_root_cause",
    "is_voluntary",
    "is_avoidable",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute cohort GRR/NRR/logo retention, validate ARR bridge, and emit churn Pareto."
    )
    parser.add_argument("csv_path", help="Path to churn cohort input CSV")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = Path(args.csv_path)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"Error reading {path}: {exc}", file=sys.stderr)
        return 2

    if not raw.strip():
        print(f"Error: CSV file is empty: {path}", file=sys.stderr)
        return 2

    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not REQUIRED_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(REQUIRED_COLS - set(reader.fieldnames or []))
        print(f"Error: missing required columns: {', '.join(missing)}", file=sys.stderr)
        return 2

    rows = list(reader)
    if not rows:
        print(f"Error: CSV has no data rows: {path}", file=sys.stderr)
        return 2

    totals = {"begin": 0.0, "expansion": 0.0, "contraction": 0.0, "churn": 0.0, "end": 0.0}
    starting_logos = len(rows)
    churned_logos = 0
    bridge_errors = []

    cohorts: dict[str, dict[str, float]] = defaultdict(lambda: {"begin": 0.0, "expansion": 0.0, "contraction": 0.0, "churn": 0.0, "end": 0.0, "logos": 0, "churned_logos": 0})
    pareto: dict[tuple[str, bool, bool], float] = defaultdict(float)

    for idx, row in enumerate(rows, start=2):
        acc = (row.get("account_id") or "").strip()
        if not acc:
            print(f"Error: row {idx} missing account_id", file=sys.stderr)
            return 2
        try:
            begin = float(row["begin_arr"])
            exp = float(row["expansion_arr"])
            contr = float(row["contraction_arr"])
            churn = float(row["churn_arr"])
            end = float(row["end_arr"])
        except (ValueError, TypeError) as exc:
            print(f"Error: invalid numeric ARR value in row {idx} ({acc}): {exc}", file=sys.stderr)
            return 2

        expected_end = round(begin + exp - contr - churn, 2)
        if abs(expected_end - round(end, 2)) > 0.05:
            bridge_errors.append(f"Row {idx} ({acc}) bridge mismatch: expected {expected_end}, got {end}")

        totals["begin"] += begin
        totals["expansion"] += exp
        totals["contraction"] += contr
        totals["churn"] += churn
        totals["end"] += end

        if churn > 0 and end == 0:
            churned_logos += 1

        ch = (row.get("cohort_channel") or "Unknown").strip()
        cohorts[ch]["begin"] += begin
        cohorts[ch]["expansion"] += exp
        cohorts[ch]["contraction"] += contr
        cohorts[ch]["churn"] += churn
        cohorts[ch]["end"] += end
        cohorts[ch]["logos"] += 1
        if churn > 0 and end == 0:
            cohorts[ch]["churned_logos"] += 1

        gross_loss = churn + contr
        if gross_loss > 0:
            cause = (row.get("normalized_root_cause") or "Unclassified").strip()
            is_vol = (row.get("is_voluntary") or "true").strip().lower() == "true"
            is_av = (row.get("is_avoidable") or "true").strip().lower() == "true"
            pareto[(cause, is_vol, is_av)] += gross_loss

    if totals["begin"] <= 0:
        print("Error: total Beginning ARR must be > 0", file=sys.stderr)
        return 2

    grr = round(((totals["begin"] - totals["contraction"] - totals["churn"]) / totals["begin"]) * 100.0, 2)
    nrr = round((totals["end"] / totals["begin"]) * 100.0, 2)
    logo_ret = round(((starting_logos - churned_logos) / starting_logos) * 100.0, 2)

    cohort_summary = {}
    for ch, d in sorted(cohorts.items()):
        c_grr = round(((d["begin"] - d["contraction"] - d["churn"]) / d["begin"]) * 100.0, 2) if d["begin"] else 0.0
        c_nrr = round((d["end"] / d["begin"]) * 100.0, 2) if d["begin"] else 0.0
        c_logo = round(((d["logos"] - d["churned_logos"]) / d["logos"]) * 100.0, 2) if d["logos"] else 0.0
        cohort_summary[ch] = {
            "starting_logos": int(d["logos"]),
            "churned_logos": int(d["churned_logos"]),
            "logo_retention_pct": c_logo,
            "begin_arr": round(d["begin"], 2),
            "churn_arr": round(d["churn"], 2),
            "contraction_arr": round(d["contraction"], 2),
            "end_arr": round(d["end"], 2),
            "grr_pct": c_grr,
            "nrr_pct": c_nrr,
        }

    total_loss = sum(pareto.values())
    pareto_list = [
        {
            "normalized_root_cause": k[0],
            "is_voluntary": k[1],
            "is_avoidable": k[2],
            "lost_arr": round(v, 2),
            "share_pct": round((v / total_loss) * 100.0, 1) if total_loss else 0.0,
        }
        for k, v in sorted(pareto.items(), key=lambda x: x[1], reverse=True)
    ]

    result = {
        "bridge_valid": len(bridge_errors) == 0,
        "bridge_errors": bridge_errors,
        "totals": {k: round(v, 2) for k, v in totals.items()},
        "starting_logos": starting_logos,
        "churned_logos": churned_logos,
        "logo_retention_pct": logo_ret,
        "grr_pct": grr,
        "nrr_pct": nrr,
        "cohorts_by_channel": cohort_summary,
        "reason_pareto": pareto_list,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Churn Forensics Summary | Bridge Valid: {result['bridge_valid']}")
        print(f"  Begin: ${totals['begin']:,.2f} | +Exp: ${totals['expansion']:,.2f} | -Contr: ${totals['contraction']:,.2f} | -Churn: ${totals['churn']:,.2f} | End: ${totals['end']:,.2f}")
        print(f"  Logo Retention: {logo_ret}% | GRR: {grr}% | NRR: {nrr}%")
        for item in pareto_list:
            print(f"  - {item['normalized_root_cause']} (vol={item['is_voluntary']}, avoid={item['is_avoidable']}): ${item['lost_arr']:,.2f} ({item['share_pct']}%)")

    return 0 if result["bridge_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
