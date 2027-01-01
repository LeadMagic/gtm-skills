#!/usr/bin/env python3
"""Compute time-decayed behavioral lead scores and 2D Fit x Behavior routing buckets."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

RULE_COLS = {"event_key", "intent_tier", "base_points", "half_life_days", "daily_cap", "is_disqualifier"}
EVENT_COLS = {"lead_id", "email", "fit_tier", "event_key", "event_date"}
VALID_FIT_TIERS = {"A", "B", "C", "D"}


def parse_args() -> argparse.Namespace:
    default_rules = Path(__file__).resolve().parent.parent / "assets" / "lead-scoring-rules.csv"
    parser = argparse.ArgumentParser(
        description="Apply half-life decay, bot filtering, and 2D Fit x Behavior routing to lead events."
    )
    parser.add_argument("events_csv", help="Path to lead events CSV")
    parser.add_argument(
        "--rules",
        default=str(default_rules),
        help=f"Path to scoring rules CSV (default: {default_rules})",
    )
    parser.add_argument(
        "--as-of",
        default=date.today().isoformat(),
        help="Evaluation date YYYY-MM-DD (default: today)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def load_rules(path: Path) -> dict[str, dict]:
    if not path.is_file():
        raise ValueError(f"Rules file not found: {path}")
    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        raise ValueError(f"Rules CSV is empty: {path}")
    reader = csv.DictReader(raw.splitlines())
    if not reader.fieldnames or not RULE_COLS.issubset(set(reader.fieldnames)):
        missing = sorted(RULE_COLS - set(reader.fieldnames or []))
        raise ValueError(f"Rules CSV missing columns: {', '.join(missing)}")
    rules: dict[str, dict] = {}
    for row in reader:
        key = row["event_key"].strip()
        rules[key] = {
            "intent_tier": row["intent_tier"].strip().lower(),
            "base_points": float(row["base_points"]),
            "half_life_days": float(row["half_life_days"]),
            "daily_cap": int(row["daily_cap"]),
            "is_disqualifier": row["is_disqualifier"].strip().lower() == "true",
        }
    if not rules:
        raise ValueError(f"Rules CSV has no rows: {path}")
    return rules


def assign_bucket(fit_tier: str, behavior_score: float, disqualified: bool) -> str:
    if disqualified or fit_tier == "D":
        return "Disqualified"
    if fit_tier in {"A", "B"}:
        if behavior_score >= 65:
            return "MQL-FastTrack"
        if behavior_score >= 40:
            return "MQL-Standard"
        return "Nurture"
    return "Nurture"


def main() -> int:
    args = parse_args()
    try:
        as_of = date.fromisoformat(args.as_of)
    except ValueError:
        print(f"Error: invalid --as-of date '{args.as_of}'", file=sys.stderr)
        return 2

    events_path = Path(args.events_csv)
    if not events_path.is_file():
        print(f"Error: events file not found: {events_path}", file=sys.stderr)
        return 2

    try:
        rules = load_rules(Path(args.rules))
        raw = events_path.read_text(encoding="utf-8")
        if not raw.strip():
            raise ValueError(f"Events CSV is empty: {events_path}")
        reader = csv.DictReader(raw.splitlines())
        if not reader.fieldnames or not EVENT_COLS.issubset(set(reader.fieldnames)):
            missing = sorted(EVENT_COLS - set(reader.fieldnames or []))
            raise ValueError(f"Events CSV missing columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError(f"Events CSV has no rows: {events_path}")
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    leads: dict[str, dict] = {}
    daily_counts: dict[tuple[str, str, str], int] = defaultdict(int)
    filtered_bot_events = 0

    for idx, row in enumerate(rows, start=2):
        lead_id = (row.get("lead_id") or "").strip()
        email = (row.get("email") or "").strip()
        fit_tier = (row.get("fit_tier") or "").strip().upper()
        event_key = (row.get("event_key") or "").strip()
        event_date_str = (row.get("event_date") or "").strip()
        delay_raw = (row.get("click_delay_sec") or "999").strip()

        if not lead_id or not email or fit_tier not in VALID_FIT_TIERS or not event_key:
            print(f"Error: invalid required field in events row {idx}", file=sys.stderr)
            return 2

        try:
            ev_date = date.fromisoformat(event_date_str)
            click_delay = float(delay_raw) if delay_raw else 999.0
        except ValueError:
            print(f"Error: invalid date/number in events row {idx}", file=sys.stderr)
            return 2

        if lead_id not in leads:
            leads[lead_id] = {
                "lead_id": lead_id,
                "email": email,
                "fit_tier": fit_tier,
                "raw_score": 0.0,
                "disqualified": False,
                "events_scored": 0,
                "events_filtered": 0,
            }

        rule = rules.get(event_key)
        if not rule:
            continue

        # Filter MPP email opens and <2s bot clicks
        if rule["intent_tier"] == "filtered" or (rule["base_points"] > 0 and click_delay < 2.0):
            leads[lead_id]["events_filtered"] += 1
            filtered_bot_events += 1
            continue

        if rule["is_disqualifier"]:
            leads[lead_id]["disqualified"] = True

        cap = rule["daily_cap"]
        if cap > 0:
            dc_key = (lead_id, event_key, event_date_str)
            if daily_counts[dc_key] >= cap:
                continue
            daily_counts[dc_key] += 1

        days_elapsed = max(0, (as_of - ev_date).days)
        hl = rule["half_life_days"]
        decayed = rule["base_points"] * (0.5 ** (days_elapsed / hl)) if hl > 0 else rule["base_points"]
        leads[lead_id]["raw_score"] += decayed
        leads[lead_id]["events_scored"] += 1

    bucket_counts = {"MQL-FastTrack": 0, "MQL-Standard": 0, "Nurture": 0, "Disqualified": 0}
    scored_leads = []
    for lead in leads.values():
        score = round(max(0.0, lead["raw_score"]), 2) if not lead["disqualified"] else 0.0
        bucket = assign_bucket(lead["fit_tier"], score, lead["disqualified"])
        bucket_counts[bucket] += 1
        scored_leads.append({
            "lead_id": lead["lead_id"],
            "email": lead["email"],
            "fit_tier": lead["fit_tier"],
            "behavior_score": score,
            "disqualified": lead["disqualified"],
            "bucket": bucket,
            "events_scored": lead["events_scored"],
            "events_filtered": lead["events_filtered"],
        })

    reconciled = sum(bucket_counts.values()) == len(leads)
    output = {
        "as_of": as_of.isoformat(),
        "input_leads": len(leads),
        "output_leads": sum(bucket_counts.values()),
        "reconciled": reconciled,
        "filtered_noise_events": filtered_bot_events,
        "bucket_counts": bucket_counts,
        "leads": scored_leads,
    }

    if args.json:
        print(json.dumps(output, indent=2))
    else:
        print(f"Behavioral Lead Scoring (as of {as_of.isoformat()})")
        print(f"  Leads: {len(leads)} | Filtered noise events: {filtered_bot_events} | Reconciled: {reconciled}")
        print(f"  Buckets: {bucket_counts}")
        for l in scored_leads:
            print(f"  - {l['lead_id']} ({l['email']}): Fit={l['fit_tier']}, Score={l['behavior_score']} -> {l['bucket']}")

    return 0 if reconciled else 1


if __name__ == "__main__":
    raise SystemExit(main())
