#!/usr/bin/env python3
"""Reconcile commercial quote math (TCV) and validate RFP bid/no-bid scorecard weights."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

QUOTE_COLS = {"line_item", "qty", "unit_price", "discount_pct", "term_months", "total_tcv"}
SCORECARD_COLS = {"criterion", "weight_pct", "score_0_to_100"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Reconcile commercial quote JSON/CSV and validate RFP bid/no-bid scorecard weights."
    )
    parser.add_argument("input_path", nargs="?", help="Optional single CSV/JSON path (auto-detected)")
    parser.add_argument("--quote", help="Path to commercial quote CSV or JSON")
    parser.add_argument("--scorecard", help="Path to RFP bid/no-bid scorecard CSV")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def load_quote_rows(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        raise ValueError(f"Empty quote file: {path}")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        if isinstance(data, dict) and "line_items" in data:
            rows = data["line_items"]
            stated_tcv = data.get("total_tcv")
            for r in rows:
                if "total_tcv" not in r and stated_tcv is not None:
                    r["total_tcv"] = stated_tcv
            return rows
        if isinstance(data, list):
            return data
        raise ValueError("Quote JSON must be a list of line items or object with 'line_items'")
    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not QUOTE_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(QUOTE_COLS - set(reader.fieldnames or []))
        raise ValueError(f"Quote CSV missing columns: {', '.join(missing)}")
    rows = list(reader)
    if not rows:
        raise ValueError("Quote CSV has no data rows")
    return rows


def check_quote(rows: list[dict]) -> dict:
    errors: list[str] = []
    computed_tcv = 0.0
    stated_tcvs: set[float] = set()
    items_out = []

    for idx, row in enumerate(rows, start=1):
        try:
            name = str(row["line_item"]).strip()
            qty = float(row["qty"])
            unit_price = float(row["unit_price"])
            discount_pct = float(row["discount_pct"])
            term_months = float(row["term_months"])
            row_tcv = float(row["total_tcv"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric/required field in quote row {idx}: {exc}") from exc

        if not name or qty <= 0 or unit_price < 0 or not (0 <= discount_pct <= 100) or term_months <= 0:
            raise ValueError(f"Out-of-range values in quote row {idx} ({name})")

        stated_tcvs.add(round(row_tcv, 2))
        expected_line = round(qty * unit_price * (1.0 - discount_pct / 100.0) * (term_months / 12.0), 2)
        if "line_total" in row and str(row["line_total"]).strip() != "":
            stated_line = round(float(row["line_total"]), 2)
            if abs(expected_line - stated_line) > 0.02:
                errors.append(
                    f"Row {idx} ({name}) line_total mismatch: expected {expected_line:.2f}, stated {stated_line:.2f}"
                )
        computed_tcv = round(computed_tcv + expected_line, 2)
        items_out.append({"line_item": name, "computed_line_total": expected_line})

    if len(stated_tcvs) != 1:
        errors.append(f"Inconsistent stated total_tcv values across rows: {sorted(stated_tcvs)}")
    stated_tcv_val = next(iter(stated_tcvs))
    if abs(computed_tcv - stated_tcv_val) > 0.02:
        errors.append(f"TCV mismatch: computed {computed_tcv:.2f} vs stated {stated_tcv_val:.2f}")

    return {
        "computed_tcv": computed_tcv,
        "stated_tcv": stated_tcv_val,
        "line_items": items_out,
        "passed": len(errors) == 0,
        "errors": errors,
    }


def check_scorecard(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        raise ValueError(f"Empty scorecard file: {path}")
    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not SCORECARD_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(SCORECARD_COLS - set(reader.fieldnames or []))
        raise ValueError(f"Scorecard CSV missing columns: {', '.join(missing)}")
    rows = list(reader)
    if not rows:
        raise ValueError("Scorecard CSV has no data rows")

    total_weight = 0.0
    weighted_score = 0.0
    errors: list[str] = []

    for idx, row in enumerate(rows, start=1):
        try:
            crit = row["criterion"].strip()
            w = float(row["weight_pct"])
            s = float(row["score_0_to_100"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid scorecard row {idx}: {exc}") from exc
        if not crit or w < 0 or not (0 <= s <= 100):
            raise ValueError(f"Out-of-range scorecard values in row {idx}")
        total_weight += w
        weighted_score += (w / 100.0) * s

    if abs(total_weight - 100.0) > 0.01:
        errors.append(f"Scorecard weights sum to {total_weight:.2f}%, expected 100.00%")

    decision = "BID" if weighted_score >= 75 else ("CONDITIONAL BID" if weighted_score >= 55 else "NO-BID")
    return {
        "total_weight_pct": round(total_weight, 2),
        "weighted_score": round(weighted_score, 2),
        "decision": decision,
        "passed": len(errors) == 0,
        "errors": errors,
    }


def main() -> int:
    args = parse_args()
    quote_path = Path(args.quote) if args.quote else None
    scorecard_path = Path(args.scorecard) if args.scorecard else None

    if args.input_path:
        p = Path(args.input_path)
        if not p.is_file():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2
        if p.suffix.lower() == ".json":
            quote_path = p
        else:
            head = p.read_text(encoding="utf-8", errors="replace").splitlines()[0] if p.read_text(encoding="utf-8", errors="replace").strip() else ""
            if "weight_pct" in head:
                scorecard_path = p
            else:
                quote_path = p

    if not quote_path and not scorecard_path:
        print("Error: provide a positional CSV/JSON path or --quote / --scorecard", file=sys.stderr)
        return 2

    out: dict = {}
    all_errors: list[str] = []

    try:
        if quote_path:
            if not quote_path.is_file():
                print(f"Error: quote file not found: {quote_path}", file=sys.stderr)
                return 2
            q_res = check_quote(load_quote_rows(quote_path))
            out["quote"] = q_res
            all_errors.extend(q_res["errors"])

        if scorecard_path:
            if not scorecard_path.is_file():
                print(f"Error: scorecard file not found: {scorecard_path}", file=sys.stderr)
                return 2
            s_res = check_scorecard(scorecard_path)
            out["scorecard"] = s_res
            all_errors.extend(s_res["errors"])
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    out["passed"] = len(all_errors) == 0
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        if "quote" in out:
            q = out["quote"]
            print(f"Quote TCV: computed=${q['computed_tcv']:.2f} vs stated=${q['stated_tcv']:.2f}")
        if "scorecard" in out:
            s = out["scorecard"]
            print(f"RFP Scorecard: weight={s['total_weight_pct']}%, score={s['weighted_score']}, decision={s['decision']}")
        for e in all_errors:
            print(f"  FAIL: {e}")

    return 0 if out["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
