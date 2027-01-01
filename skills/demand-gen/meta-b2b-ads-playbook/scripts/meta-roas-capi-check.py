#!/usr/bin/env python3
"""Validate Meta CAPI event spec (event_id deduplication & match keys) and compute margin-adjusted ROAS."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_EVENTS = {"Lead", "CRM_SQL_Qualified", "CRM_Closed_Won"}
RECOMMENDED_MATCH_KEYS = {"em", "fbp", "fbc"}


def load_spec(path: Path) -> dict:
    if not path.is_file():
        raise ValueError(f"Spec file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Spec file is empty: {path}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed JSON in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("JSON root must be an object.")
    return data


def validate_capi(spec: dict) -> list[str]:
    failures: list[str] = []
    capi = spec.get("capi_spec")
    if not isinstance(capi, dict):
        return ["Missing 'capi_spec' object in input JSON."]

    if capi.get("deduplication_enabled") is not True:
        failures.append("CAPI deduplication_enabled must be true.")
    if capi.get("deduplication_key") != "event_id":
        failures.append("CAPI deduplication_key must be 'event_id'.")

    emq = capi.get("target_emq")
    if not isinstance(emq, (int, float)) or emq < 6.0:
        failures.append(f"CAPI target_emq must be >= 6.0 (got {emq!r}).")

    events = capi.get("events")
    if not isinstance(events, list) or not events:
        failures.append("CAPI events list is missing or empty.")
        return failures

    seen_names: set[str] = set()
    for ev in events:
        if not isinstance(ev, dict):
            failures.append("Each CAPI event entry must be an object.")
            continue
        name = ev.get("event_name")
        if name:
            seen_names.add(str(name))
        if ev.get("requires_event_id") is not True:
            failures.append(f"Event '{name}' must set requires_event_id=true.")
        keys = set(ev.get("match_keys") or [])
        missing_keys = RECOMMENDED_MATCH_KEYS - keys
        if missing_keys:
            failures.append(f"Event '{name}' missing match keys: {sorted(missing_keys)}")

    missing_events = REQUIRED_EVENTS - seen_names
    if missing_events:
        failures.append(f"Missing required CAPI events: {sorted(missing_events)}")

    return failures


def compute_economics(econ: dict) -> dict[str, float]:
    required = ("monthly_spend", "cpm", "ctr", "lp_cvr", "sql_rate", "win_rate", "acv", "gross_margin")
    for k in required:
        if k not in econ or econ[k] in (None, ""):
            raise ValueError(f"Missing economics field: {k}")
        if not isinstance(econ[k], (int, float)):
            raise ValueError(f"Economics field '{k}' must be numeric.")

    spend = float(econ["monthly_spend"])
    cpm = float(econ["cpm"])
    ctr = float(econ["ctr"])
    lp_cvr = float(econ["lp_cvr"])
    sql_rate = float(econ["sql_rate"])
    win_rate = float(econ["win_rate"])
    acv = float(econ["acv"])
    margin = float(econ["gross_margin"])

    if spend <= 0 or cpm <= 0 or acv <= 0:
        raise ValueError("monthly_spend, cpm, and acv must be > 0")
    for rate_name, rate in (("ctr", ctr), ("lp_cvr", lp_cvr), ("sql_rate", sql_rate), ("win_rate", win_rate), ("gross_margin", margin)):
        if not (0 < rate <= 1):
            raise ValueError(f"{rate_name} must be in (0, 1]")

    impressions = (spend / cpm) * 1000.0
    clicks = impressions * ctr
    leads = clicks * lp_cvr
    sqls = leads * sql_rate
    won_deals = sqls * win_rate
    won_arr = won_deals * acv
    gross_profit = won_arr * margin
    cac = spend / won_deals if won_deals > 0 else 0.0
    cpl = spend / leads if leads > 0 else 0.0
    gross_roas = won_arr / spend
    margin_adjusted_roas = gross_profit / spend

    return {
        "monthly_spend": round(spend, 2),
        "impressions": round(impressions, 1),
        "clicks": round(clicks, 1),
        "leads": round(leads, 2),
        "sqls": round(sqls, 2),
        "won_deals": round(won_deals, 2),
        "won_arr": round(won_arr, 2),
        "gross_profit": round(gross_profit, 2),
        "cpl": round(cpl, 2),
        "cac": round(cac, 2),
        "gross_roas": round(gross_roas, 2),
        "margin_adjusted_roas": round(margin_adjusted_roas, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Meta CAPI event_id spec and compute margin-adjusted ROAS / CAC."
    )
    parser.add_argument("spec_json", help="Path to Meta CAPI + economics JSON file")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    try:
        spec = load_spec(Path(args.spec_json))
        econ_in = spec.get("economics")
        if not isinstance(econ_in, dict):
            raise ValueError("Missing 'economics' object in input JSON.")
        metrics = compute_economics(econ_in)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    capi_failures = validate_capi(spec)
    if metrics["margin_adjusted_roas"] < 1.0:
        capi_failures.append(
            f"Margin-adjusted ROAS {metrics['margin_adjusted_roas']:.2f}x is below 1.0x break-even."
        )

    payload = {
        "capi_valid": len(capi_failures) == 0,
        "failures": capi_failures,
        "economics": metrics,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Meta CAPI Check: {'PASS' if payload['capi_valid'] else 'FAIL'} | "
            f"Gross ROAS: {metrics['gross_roas']:.2f}x | "
            f"Margin-Adjusted ROAS: {metrics['margin_adjusted_roas']:.2f}x | "
            f"CAC: ${metrics['cac']:,.2f}"
        )
        if capi_failures:
            for f in capi_failures:
                print(f"  - {f}")

    return 0 if payload["capi_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
