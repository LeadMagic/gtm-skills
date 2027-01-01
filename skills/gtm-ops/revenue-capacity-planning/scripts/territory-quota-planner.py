#!/usr/bin/env python3
"""Plan ramp/attainment-adjusted ARR capacity, territory balance CV, and pipeline coverage."""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

REQUIRED_COLS = (
    "territory_id",
    "segment",
    "ae_count",
    "ramped_fte",
    "street_quota_per_ae",
    "attainment_pct",
    "attrition_pct",
    "icp_accounts",
    "tam_potential_usd",
    "win_rate_pct",
)


def parse_pos(raw: str, field: str, row_num: int, allow_zero: bool = False) -> float:
    try:
        val = float((raw or "").strip().replace(",", "").replace("$", ""))
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid number for {field}: {raw!r}") from exc
    if val < 0 or (not allow_zero and val == 0):
        raise ValueError(f"Row {row_num}: {field} must be {'>= 0' if allow_zero else '> 0'}")
    return val


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute ramp/attainment-adjusted ARR capacity, territory load CV, and required pipeline coverage."
    )
    parser.add_argument("csv_path", help="Path to territory-balance-sheet.csv")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--max-cv-pct",
        type=float,
        default=25.0,
        help="Maximum allowed coefficient of variation (%%) for territory account/TAM load (default: 25.0)",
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
        missing = [c for c in REQUIRED_COLS if c not in reader.fieldnames]
        if missing:
            print(f"Error: missing required CSV columns: {', '.join(missing)}", file=sys.stderr)
            return 2
        rows = list(reader)
        if not rows:
            print("Error: CSV contains 0 data rows.", file=sys.stderr)
            return 2

        territories: list[dict[str, object]] = []
        accounts_per_ae_list: list[float] = []
        tam_per_ae_list: list[float] = []
        total_gross_capacity = 0.0
        total_adjusted_capacity = 0.0
        total_pipeline_required = 0.0

        for idx, row in enumerate(rows, start=2):
            tid = (row.get("territory_id") or "").strip()
            seg = (row.get("segment") or "").strip()
            if not tid or not seg:
                raise ValueError(f"Row {idx}: missing territory_id or segment")
            ae_count = parse_pos(row.get("ae_count", ""), "ae_count", idx)
            ramped_fte = parse_pos(row.get("ramped_fte", ""), "ramped_fte", idx)
            quota = parse_pos(row.get("street_quota_per_ae", ""), "street_quota_per_ae", idx)
            att_pct = parse_pos(row.get("attainment_pct", ""), "attainment_pct", idx)
            attr_pct = parse_pos(row.get("attrition_pct", ""), "attrition_pct", idx, allow_zero=True)
            icp_accts = parse_pos(row.get("icp_accounts", ""), "icp_accounts", idx)
            tam_usd = parse_pos(row.get("tam_potential_usd", ""), "tam_potential_usd", idx)
            win_rate_pct = parse_pos(row.get("win_rate_pct", ""), "win_rate_pct", idx)
            if att_pct > 150 or attr_pct >= 100 or win_rate_pct > 100:
                raise ValueError(f"Row {idx}: percentage out of valid bounds")

            gross_cap = ramped_fte * quota
            adj_cap = gross_cap * (att_pct / 100.0) * (1.0 - attr_pct / 100.0)
            req_coverage_x = 100.0 / win_rate_pct
            req_pipeline = adj_cap * req_coverage_x
            accts_per_ae = icp_accts / ae_count
            tam_per_ae = tam_usd / ae_count

            accounts_per_ae_list.append(accts_per_ae)
            tam_per_ae_list.append(tam_per_ae)
            total_gross_capacity += gross_cap
            total_adjusted_capacity += adj_cap
            total_pipeline_required += req_pipeline

            territories.append(
                {
                    "territory_id": tid,
                    "segment": seg,
                    "ae_count": ae_count,
                    "ramped_fte": ramped_fte,
                    "gross_capacity_arr": round(gross_cap, 2),
                    "adjusted_capacity_arr": round(adj_cap, 2),
                    "required_coverage_ratio": round(req_coverage_x, 2),
                    "required_pipeline_usd": round(req_pipeline, 2),
                    "accounts_per_ae": round(accts_per_ae, 2),
                    "tam_per_ae_usd": round(tam_per_ae, 2),
                }
            )
    except (csv.Error, ValueError) as exc:
        print(f"Error: malformed CSV input: {exc}", file=sys.stderr)
        return 2

    def calc_cv(vals: list[float]) -> float:
        if len(vals) < 2:
            return 0.0
        mean_v = statistics.mean(vals)
        if mean_v == 0:
            return 0.0
        return round((statistics.stdev(vals) / mean_v) * 100.0, 2)

    accounts_cv_pct = calc_cv(accounts_per_ae_list)
    tam_cv_pct = calc_cv(tam_per_ae_list)
    imbalanced = accounts_cv_pct > args.max_cv_pct or tam_cv_pct > args.max_cv_pct
    gate_passed = not imbalanced

    payload = {
        "territories_evaluated": len(territories),
        "total_gross_capacity_arr": round(total_gross_capacity, 2),
        "total_adjusted_capacity_arr": round(total_adjusted_capacity, 2),
        "total_required_pipeline_usd": round(total_pipeline_required, 2),
        "accounts_per_ae_cv_pct": accounts_cv_pct,
        "tam_per_ae_cv_pct": tam_cv_pct,
        "max_cv_pct_threshold": args.max_cv_pct,
        "territories_balanced": gate_passed,
        "territories": territories,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Territory Capacity ({len(territories)} territories | Gross=${total_gross_capacity:,.0f} | "
            f"Adjusted=${total_adjusted_capacity:,.0f} | ReqPipeline=${total_pipeline_required:,.0f} | "
            f"AccountsCV={accounts_cv_pct:.1f}% | TAM_CV={tam_cv_pct:.1f}%)"
        )
        for t in territories:
            print(
                f"  - {t['territory_id']} ({t['segment']}): adj_cap=${t['adjusted_capacity_arr']:,.0f}, "
                f"cov={t['required_coverage_ratio']}x, accts/AE={t['accounts_per_ae']}, "
                f"TAM/AE=${t['tam_per_ae_usd']:,.0f}"
            )
        if imbalanced:
            print(
                f"FAIL: territory load CV exceeds {args.max_cv_pct:.1f}% "
                f"(accounts CV={accounts_cv_pct:.1f}%, TAM CV={tam_cv_pct:.1f}%).",
                file=sys.stderr,
            )

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
