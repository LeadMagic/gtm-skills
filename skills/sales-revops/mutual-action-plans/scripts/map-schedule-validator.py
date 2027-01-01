#!/usr/bin/env python3
"""Validate Mutual Action Plan milestone CSV schedule, owners, exit artifacts, and dependencies."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path

REQUIRED_COLS = {
    "milestone_id",
    "milestone",
    "start_date",
    "due_date",
    "depends_on",
    "buyer_owner",
    "seller_owner",
    "exit_artifact",
    "target_go_live",
}
MISSING_TOKENS = {"", "tbd", "unknown", "none", "unassigned", "n/a"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate MAP milestone CSV schedule and dependencies.")
    parser.add_argument("csv_path", help="Path to MAP milestone CSV")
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
        print(f"Error: missing required CSV columns: {', '.join(missing)}", file=sys.stderr)
        return 2

    rows = list(reader)
    if not rows:
        print(f"Error: CSV has no milestone rows: {path}", file=sys.stderr)
        return 2

    milestones: dict[str, dict] = {}
    errors: list[str] = []

    for idx, row in enumerate(rows, start=2):
        mid = (row.get("milestone_id") or "").strip()
        name = (row.get("milestone") or "").strip()
        start_s = (row.get("start_date") or "").strip()
        due_s = (row.get("due_date") or "").strip()
        deps_s = (row.get("depends_on") or "").strip()
        buyer_own = (row.get("buyer_owner") or "").strip()
        seller_own = (row.get("seller_owner") or "").strip()
        artifact = (row.get("exit_artifact") or "").strip()
        golive_s = (row.get("target_go_live") or "").strip()

        if not mid or not name:
            print(f"Error: row {idx} missing milestone_id or milestone", file=sys.stderr)
            return 2

        try:
            start_d = date.fromisoformat(start_s)
            due_d = date.fromisoformat(due_s)
            golive_d = date.fromisoformat(golive_s)
        except ValueError:
            print(f"Error: row {idx} ({mid}) has invalid ISO date", file=sys.stderr)
            return 2

        if start_d > due_d:
            errors.append(f"{mid} start_date ({start_d}) is after due_date ({due_d}).")
        if due_d > golive_d:
            errors.append(f"{mid} due_date ({due_d}) exceeds target_go_live ({golive_d}).")
        if buyer_own.lower() in MISSING_TOKENS:
            errors.append(f"{mid} missing named buyer_owner.")
        if seller_own.lower() in MISSING_TOKENS:
            errors.append(f"{mid} missing named seller_owner.")
        if artifact.lower() in MISSING_TOKENS:
            errors.append(f"{mid} missing observable exit_artifact.")

        deps = [d.strip() for d in deps_s.replace(",", ";").split(";") if d.strip() and d.strip().lower() != "none"]
        if mid in deps:
            errors.append(f"{mid} has self-referential dependency.")

        milestones[mid] = {"start": start_d, "due": due_d, "deps": deps}

    for mid, m in milestones.items():
        for dep in m["deps"]:
            if dep not in milestones:
                errors.append(f"{mid} depends on unknown milestone '{dep}'.")
                continue
            if mid in milestones[dep]["deps"]:
                errors.append(f"Circular dependency between {mid} and {dep}.")
            if milestones[dep]["due"] > m["due"]:
                errors.append(f"Dependency inversion: {mid} due {m['due']} before dependency {dep} due {milestones[dep]['due']}.")

    result = {
        "milestone_count": len(milestones),
        "passed": len(errors) == 0,
        "errors": errors,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["passed"] else "FAIL"
        print(f"MAP Schedule Validator ({status}): {len(milestones)} milestones checked")
        for e in errors:
            print(f"  - {e}")

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
