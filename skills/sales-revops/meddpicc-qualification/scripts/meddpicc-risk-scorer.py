#!/usr/bin/env python3
"""Score MEDDPICC CSV/JSON scorecards and flag late-stage critical evidence gaps."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED_COLS = {"opportunity_id", "account", "stage", "dimension", "status", "owner", "buyer_quote_citation"}
STATUS_POINTS = {"confirmed": 1.0, "partial": 0.5, "open": 0.0}
LATE_STAGES = {"proposal", "negotiation", "commit"}
STAGE_MULTIPLIERS = {"discovery": 0.85, "validation": 0.95, "proposal": 1.0, "negotiation": 1.0, "commit": 1.0}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compute stage-weighted MEDDPICC score and flag critical risk.")
    parser.add_argument("input_path", help="Path to MEDDPICC CSV or JSON scorecard")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when critical_risk is true")
    return parser.parse_args()


def load_rows(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        raise ValueError(f"Empty input file: {path}")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        if isinstance(data, dict) and "dimensions" in data:
            rows = []
            for d in data["dimensions"]:
                rows.append({
                    "opportunity_id": data.get("opportunity_id", ""),
                    "account": data.get("account", ""),
                    "stage": data.get("stage", ""),
                    "dimension": d.get("dimension", ""),
                    "status": d.get("status", ""),
                    "owner": d.get("owner", ""),
                    "buyer_quote_citation": d.get("buyer_quote_citation", ""),
                })
            return rows
        if isinstance(data, list):
            return data
        raise ValueError("JSON must be a list of rows or object with 'dimensions'")
    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not REQUIRED_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(REQUIRED_COLS - set(reader.fieldnames or []))
        raise ValueError(f"CSV missing required columns: {', '.join(missing)}")
    rows = list(reader)
    if not rows:
        raise ValueError("CSV contains no data rows")
    return rows


def main() -> int:
    args = parse_args()
    path = Path(args.input_path)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    try:
        rows = load_rows(path)
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    deals: dict[str, dict] = {}
    for idx, row in enumerate(rows, start=1):
        opp_id = str(row.get("opportunity_id", "")).strip()
        acc = str(row.get("account", "")).strip()
        stage = str(row.get("stage", "")).strip()
        dim = str(row.get("dimension", "")).strip()
        status = str(row.get("status", "")).strip().lower()
        quote = str(row.get("buyer_quote_citation", "")).strip()

        if not opp_id or not acc or not stage or not dim or status not in STATUS_POINTS:
            print(f"Error: invalid/missing field in row {idx}", file=sys.stderr)
            return 2

        d = deals.setdefault(opp_id, {
            "opportunity_id": opp_id,
            "account": acc,
            "stage": stage,
            "dims": {},
            "critical_flags": [],
        })
        d["dims"][dim.lower()] = {"status": status, "quote": quote}

        if status == "confirmed" and (not quote or "conspicuous absence" in quote.lower() or len(quote) < 10):
            d["critical_flags"].append(f"Confirmed '{dim}' lacks verbatim buyer quote citation")

    results = []
    any_critical = False
    for opp_id, d in deals.items():
        stage_l = d["stage"].lower()
        pts = sum(STATUS_POINTS[v["status"]] for v in d["dims"].values())
        max_pts = max(8, len(d["dims"]))
        mult = STAGE_MULTIPLIERS.get(stage_l, 1.0)
        score_pct = round((pts / max_pts) * 100.0 * mult, 1)

        if stage_l in LATE_STAGES:
            eb = d["dims"].get("economic buyer", {})
            pp = d["dims"].get("paper process", {})
            if eb.get("status") != "confirmed":
                d["critical_flags"].append(f"Late-stage ({d['stage']}) missing Confirmed Economic Buyer")
            if pp.get("status") != "confirmed":
                d["critical_flags"].append(f"Late-stage ({d['stage']}) missing Confirmed Paper Process")

        is_crit = len(d["critical_flags"]) > 0
        if is_crit:
            any_critical = True

        results.append({
            "opportunity_id": opp_id,
            "account": d["account"],
            "stage": d["stage"],
            "dimensions_scored": len(d["dims"]),
            "stage_weighted_score_pct": score_pct,
            "critical_risk": is_crit,
            "critical_flags": d["critical_flags"],
        })

    output = {"deals_inspected": len(results), "any_critical_risk": any_critical, "deals": results}
    if args.json:
        print(json.dumps(output, indent=2))
    else:
        for r in results:
            print(f"{r['opportunity_id']} ({r['account']}, {r['stage']}): score={r['stage_weighted_score_pct']}% | critical_risk={r['critical_risk']}")
            for f in r["critical_flags"]:
                print(f"  [FLAG] {f}")

    if args.strict and any_critical:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
