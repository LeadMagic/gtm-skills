#!/usr/bin/env python3
"""Compute community activation rate, sourced vs influenced pipeline, and retention delta."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_COLS = (
    "member_id",
    "cohort_month",
    "activated",
    "sourced_pipeline",
    "influenced_pipeline",
    "self_reported",
)


def parse_bool(raw: str, field: str, row_num: int) -> bool:
    val = (raw or "").strip().lower()
    if val in ("true", "1", "yes", "y"):
        return True
    if val in ("false", "0", "no", "n"):
        return False
    raise ValueError(f"Row {row_num}: invalid boolean for {field}: {raw!r}")


def parse_money(raw: str, field: str, row_num: int) -> float:
    try:
        val = float((raw or "").strip().replace(",", "").replace("$", ""))
    except ValueError as exc:
        raise ValueError(f"Row {row_num}: invalid numeric value for {field}: {raw!r}") from exc
    if val < 0:
        raise ValueError(f"Row {row_num}: {field} cannot be negative ({val})")
    return val


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute CLG activation, sourced/influenced pipeline, and retention delta from CSV."
    )
    parser.add_argument("csv_path", help="Path to community member/cohort CSV")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--min-activation-pct",
        type=float,
        default=30.0,
        help="Minimum activation rate %% to pass domain gate (default: 30.0)",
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
            print("Error: CSV contains header only and 0 data rows.", file=sys.stderr)
            return 2

        has_retention = "retained_90d" in reader.fieldnames
        cohorts: dict[str, dict[str, float | int]] = defaultdict(
            lambda: {
                "members": 0,
                "activated": 0,
                "sourced_pipeline": 0.0,
                "influenced_pipeline": 0.0,
                "self_reported": 0,
            }
        )

        total_members = 0
        total_activated = 0
        total_sourced = 0.0
        total_influenced = 0.0
        total_self_reported = 0
        act_retained = 0
        act_total = 0
        non_retained = 0
        non_total = 0

        for idx, row in enumerate(rows, start=2):
            member_id = (row.get("member_id") or "").strip()
            cohort = (row.get("cohort_month") or "").strip()
            if not member_id or not cohort:
                raise ValueError(f"Row {idx}: missing member_id or cohort_month")
            activated = parse_bool(row.get("activated", ""), "activated", idx)
            sourced = parse_money(row.get("sourced_pipeline", ""), "sourced_pipeline", idx)
            influenced = parse_money(row.get("influenced_pipeline", ""), "influenced_pipeline", idx)
            self_rep = parse_bool(row.get("self_reported", ""), "self_reported", idx)

            total_members += 1
            if activated:
                total_activated += 1
            total_sourced += sourced
            total_influenced += influenced
            if self_rep:
                total_self_reported += 1

            c = cohorts[cohort]
            c["members"] += 1
            c["activated"] += 1 if activated else 0
            c["sourced_pipeline"] += sourced
            c["influenced_pipeline"] += influenced
            c["self_reported"] += 1 if self_rep else 0

            if has_retention:
                retained = parse_bool(row.get("retained_90d", ""), "retained_90d", idx)
                if activated:
                    act_total += 1
                    if retained:
                        act_retained += 1
                else:
                    non_total += 1
                    if retained:
                        non_retained += 1
    except (csv.Error, ValueError) as exc:
        print(f"Error: malformed CSV input: {exc}", file=sys.stderr)
        return 2

    activation_rate_pct = round((total_activated / total_members) * 100.0, 2)
    self_reported_share_pct = round((total_self_reported / total_members) * 100.0, 2)

    retention_delta_pp: float | None = None
    act_ret_pct: float | None = None
    non_ret_pct: float | None = None
    if has_retention and act_total > 0 and non_total > 0:
        act_ret_pct = round((act_retained / act_total) * 100.0, 2)
        non_ret_pct = round((non_retained / non_total) * 100.0, 2)
        retention_delta_pp = round(act_ret_pct - non_ret_pct, 2)

    cohort_summary = []
    for cm in sorted(cohorts):
        c = cohorts[cm]
        m_cnt = int(c["members"])
        a_cnt = int(c["activated"])
        cohort_summary.append(
            {
                "cohort_month": cm,
                "members": m_cnt,
                "activated": a_cnt,
                "activation_rate_pct": round((a_cnt / m_cnt) * 100.0, 2),
                "sourced_pipeline": round(float(c["sourced_pipeline"]), 2),
                "influenced_pipeline": round(float(c["influenced_pipeline"]), 2),
                "self_reported_count": int(c["self_reported"]),
            }
        )

    gate_passed = activation_rate_pct >= args.min_activation_pct
    payload = {
        "total_members": total_members,
        "activated_members": total_activated,
        "activation_rate_pct": activation_rate_pct,
        "sourced_pipeline": round(total_sourced, 2),
        "influenced_pipeline": round(total_influenced, 2),
        "self_reported_members": total_self_reported,
        "self_reported_share_pct": self_reported_share_pct,
        "activated_retention_pct": act_ret_pct,
        "non_activated_retention_pct": non_ret_pct,
        "retention_delta_pp": retention_delta_pp,
        "min_activation_pct_required": args.min_activation_pct,
        "gate_passed": gate_passed,
        "cohorts": cohort_summary,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"CLG Attribution ({total_members} members | Activation={activation_rate_pct:.1f}% | "
            f"Sourced=${total_sourced:,.0f} | Influenced=${total_influenced:,.0f})"
        )
        if retention_delta_pp is not None:
            print(
                f"  Retention: activated={act_ret_pct:.1f}% vs non-activated={non_ret_pct:.1f}% "
                f"(delta={retention_delta_pp:+.1f} pp)"
            )
        for cs in cohort_summary:
            print(
                f"  - {cs['cohort_month']}: {cs['activated']}/{cs['members']} ({cs['activation_rate_pct']:.1f}%), "
                f"sourced=${cs['sourced_pipeline']:,.0f}, influenced=${cs['influenced_pipeline']:,.0f}"
            )
        if not gate_passed:
            print(
                f"FAIL: activation rate {activation_rate_pct:.1f}% < {args.min_activation_pct:.1f}%.",
                file=sys.stderr,
            )

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
