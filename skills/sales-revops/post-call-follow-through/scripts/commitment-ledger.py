#!/usr/bin/env python3
"""Analyze cross-call commitment ledger CSV for aging, missing owners, and SLA rate."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path

REQUIRED_COLS = {
    "commitment_id",
    "account",
    "owner",
    "owner_side",
    "action",
    "due_date",
    "status",
    "source_call_date",
}

OPEN_STATUSES = {"open", "in_progress", "pending"}
DONE_STATUSES = {"completed", "done", "closed"}
MISSING_OWNER_TOKENS = {"", "tbd", "unassigned", "none", "n/a", "unknown"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sweep commitment-ledger.csv for overdue, due-soon (<=3d), missing owners, and SLA rate."
    )
    parser.add_argument("csv_path", help="Path to commitment-ledger CSV file")
    parser.add_argument(
        "--as-of",
        default=date.today().isoformat(),
        help="Evaluation date in YYYY-MM-DD (default: today)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any overdue or missing-owner items exist",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        as_of = date.fromisoformat(args.as_of)
    except ValueError:
        print(f"Error: invalid --as-of date '{args.as_of}' (expected YYYY-MM-DD)", file=sys.stderr)
        return 2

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
        print(f"Error: missing required CSV columns: {', '.join(missing)}", file=sys.stderr)
        return 2

    rows = list(reader)
    if not rows:
        print(f"Error: CSV contains header only with no commitment rows: {path}", file=sys.stderr)
        return 2

    overdue = []
    due_soon = []
    missing_owners = []
    completed_count = 0
    seller_total = 0
    seller_done = 0
    buyer_total = 0
    buyer_done = 0

    for idx, row in enumerate(rows, start=2):
        cid = (row.get("commitment_id") or "").strip()
        account = (row.get("account") or "").strip()
        owner = (row.get("owner") or "").strip()
        side = (row.get("owner_side") or "").strip().lower()
        action = (row.get("action") or "").strip()
        due_raw = (row.get("due_date") or "").strip()
        status = (row.get("status") or "").strip().lower()
        src_raw = (row.get("source_call_date") or "").strip()

        if not cid or not account or not action:
            print(f"Error: row {idx} missing commitment_id, account, or action", file=sys.stderr)
            return 2

        try:
            due_dt = date.fromisoformat(due_raw)
            date.fromisoformat(src_raw)
        except ValueError:
            print(f"Error: row {idx} ({cid}) has invalid ISO date (due_date='{due_raw}', source_call_date='{src_raw}')", file=sys.stderr)
            return 2

        is_done = status in DONE_STATUSES
        is_open = status in OPEN_STATUSES
        if not is_done and not is_open:
            print(f"Error: row {idx} ({cid}) has unknown status '{status}'", file=sys.stderr)
            return 2

        if side == "seller":
            seller_total += 1
            if is_done:
                seller_done += 1
        elif side == "buyer":
            buyer_total += 1
            if is_done:
                buyer_done += 1

        if is_done:
            completed_count += 1

        if owner.lower() in MISSING_OWNER_TOKENS:
            missing_owners.append({"commitment_id": cid, "account": account, "action": action, "due_date": due_raw})

        if is_open:
            delta = (due_dt - as_of).days
            if delta < 0:
                overdue.append({
                    "commitment_id": cid,
                    "account": account,
                    "owner": owner or "UNASSIGNED",
                    "owner_side": side,
                    "action": action,
                    "due_date": due_raw,
                    "days_overdue": abs(delta),
                })
            elif 0 <= delta <= 3:
                due_soon.append({
                    "commitment_id": cid,
                    "account": account,
                    "owner": owner or "UNASSIGNED",
                    "owner_side": side,
                    "action": action,
                    "due_date": due_raw,
                    "days_remaining": delta,
                })

    total = len(rows)
    sla_rate = round((completed_count / total) * 100.0, 1)
    seller_sla = round((seller_done / seller_total) * 100.0, 1) if seller_total else None
    buyer_sla = round((buyer_done / buyer_total) * 100.0, 1) if buyer_total else None

    result = {
        "as_of": as_of.isoformat(),
        "total_commitments": total,
        "completed": completed_count,
        "promise_keeping_sla_pct": sla_rate,
        "seller_sla_pct": seller_sla,
        "buyer_sla_pct": buyer_sla,
        "overdue_count": len(overdue),
        "due_within_3d_count": len(due_soon),
        "missing_owner_count": len(missing_owners),
        "overdue": overdue,
        "due_within_3d": due_soon,
        "missing_owners": missing_owners,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Commitment Ledger Sweep (as of {as_of.isoformat()})")
        print(f"  Total: {total} | Completed: {completed_count} | Overall SLA: {sla_rate}%")
        if seller_sla is not None:
            print(f"  Seller SLA: {seller_sla}% ({seller_done}/{seller_total}) | Buyer SLA: {buyer_sla}% ({buyer_done}/{buyer_total})")
        print(f"  Overdue: {len(overdue)} | Due <=3d: {len(due_soon)} | Missing Owner: {len(missing_owners)}")
        for item in overdue:
            print(f"  [OVERDUE {item['days_overdue']}d] {item['commitment_id']} ({item['account']}) - {item['owner']}: {item['action']} (due {item['due_date']})")
        for item in due_soon:
            print(f"  [DUE SOON {item['days_remaining']}d] {item['commitment_id']} ({item['account']}) - {item['owner']}: {item['action']} (due {item['due_date']})")
        for item in missing_owners:
            print(f"  [MISSING OWNER] {item['commitment_id']} ({item['account']}): {item['action']}")

    if args.strict and (overdue or missing_owners):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
