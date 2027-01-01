#!/usr/bin/env python3
"""Calculate outbound domain/inbox capacity and 4-week warmup ramp schedule."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

GOOGLE_WORKSPACE_TECH_CEILING = 2000


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute required outbound sends, domains, inboxes, and 4-week warmup ramp."
    )
    parser.add_argument("--config", help="Optional JSON config file (overrides defaults)")
    parser.add_argument("--target-meetings", type=int, help="Monthly target meetings")
    parser.add_argument("--reply-rate", type=float, help="Reply rate as decimal (e.g. 0.04)")
    parser.add_argument("--positive-reply-rate", type=float, help="Positive share of replies as decimal (e.g. 0.35)")
    parser.add_argument("--meeting-book-rate", type=float, help="Meeting book rate from positive replies (e.g. 0.50)")
    parser.add_argument("--inboxes-per-domain", type=int, help="Max inboxes per domain (recommended 2-3)")
    parser.add_argument("--daily-cap-per-inbox", type=int, help="Cold reputation daily cap per inbox (30-50)")
    parser.add_argument("--sending-days-per-month", type=int, help="Sending days per month (default 22)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    cfg = {
        "target_meetings": 25,
        "reply_rate": 0.04,
        "positive_reply_rate": 0.35,
        "meeting_book_rate": 0.50,
        "inboxes_per_domain": 2,
        "daily_cap_per_inbox": 40,
        "sending_days_per_month": 22,
    }

    if args.config:
        p = Path(args.config)
        if not p.is_file():
            print(f"Error: config file not found: {p}", file=sys.stderr)
            return 2
        try:
            raw = p.read_text(encoding="utf-8")
            if not raw.strip():
                raise ValueError("Config JSON is empty")
            loaded = json.loads(raw)
            if not isinstance(loaded, dict):
                raise ValueError("Config JSON must be an object")
            cfg.update(loaded)
        except (ValueError, json.JSONDecodeError, OSError) as exc:
            print(f"Error loading config: {exc}", file=sys.stderr)
            return 2
    elif args.target_meetings is None:
        print("Error: provide --config <json> or --target-meetings", file=sys.stderr)
        return 2

    for key in (
        "target_meetings",
        "reply_rate",
        "positive_reply_rate",
        "meeting_book_rate",
        "inboxes_per_domain",
        "daily_cap_per_inbox",
        "sending_days_per_month",
    ):
        val = getattr(args, key)
        if val is not None:
            cfg[key] = val

    try:
        target_meetings = int(cfg["target_meetings"])
        reply_rate = float(cfg["reply_rate"])
        pos_rate = float(cfg["positive_reply_rate"])
        book_rate = float(cfg["meeting_book_rate"])
        inboxes_per_domain = int(cfg["inboxes_per_domain"])
        daily_cap = int(cfg["daily_cap_per_inbox"])
        sending_days = int(cfg["sending_days_per_month"])
    except (KeyError, TypeError, ValueError) as exc:
        print(f"Error: invalid numeric parameter: {exc}", file=sys.stderr)
        return 2

    if (
        target_meetings <= 0
        or not (0 < reply_rate <= 1)
        or not (0 < pos_rate <= 1)
        or not (0 < book_rate <= 1)
        or inboxes_per_domain <= 0
        or daily_cap <= 0
        or sending_days <= 0
    ):
        print("Error: all rates must be in (0, 1] and counts/caps must be > 0", file=sys.stderr)
        return 2

    meeting_per_send = reply_rate * pos_rate * book_rate
    required_monthly_sends = math.ceil(target_meetings / meeting_per_send)
    required_daily_sends = math.ceil(required_monthly_sends / sending_days)
    required_inboxes = math.ceil(required_daily_sends / daily_cap)
    required_domains = math.ceil(required_inboxes / inboxes_per_domain)

    warmup_schedule = [
        {"week": 1, "daily_per_inbox": max(5, round(daily_cap * 0.25)), "total_daily_capacity": required_inboxes * max(5, round(daily_cap * 0.25))},
        {"week": 2, "daily_per_inbox": max(10, round(daily_cap * 0.50)), "total_daily_capacity": required_inboxes * max(10, round(daily_cap * 0.50))},
        {"week": 3, "daily_per_inbox": max(15, round(daily_cap * 0.75)), "total_daily_capacity": required_inboxes * max(15, round(daily_cap * 0.75))},
        {"week": 4, "daily_per_inbox": daily_cap, "total_daily_capacity": required_inboxes * daily_cap},
    ]

    result = {
        "inputs": cfg,
        "google_workspace_technical_ceiling_per_inbox": GOOGLE_WORKSPACE_TECH_CEILING,
        "cold_reputation_budget_per_inbox": daily_cap,
        "effective_meeting_rate_per_send": round(meeting_per_send, 6),
        "required_monthly_sends": required_monthly_sends,
        "required_daily_sends": required_daily_sends,
        "required_inboxes": required_inboxes,
        "required_domains": required_domains,
        "backup_inboxes_recommended_1_to_1": required_inboxes,
        "warmup_ramp_4_weeks": warmup_schedule,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Outbound Capacity & Warmup Plan")
        print(f"  Target: {target_meetings} meetings/mo -> {required_monthly_sends:,} sends/mo ({required_daily_sends:,}/day)")
        print(f"  Infrastructure: {required_inboxes} active inboxes across {required_domains} domains ({inboxes_per_domain}/domain)")
        print(f"  Cold Reputation Budget: {daily_cap}/inbox/day (vs Google Workspace technical ceiling {GOOGLE_WORKSPACE_TECH_CEILING}/day)")
        for w in warmup_schedule:
            print(f"  Week {w['week']}: {w['daily_per_inbox']}/inbox/day ({w['total_daily_capacity']} total/day)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
