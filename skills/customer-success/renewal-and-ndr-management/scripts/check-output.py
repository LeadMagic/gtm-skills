#!/usr/bin/env python3
"""Validate Renewal and NDR Management deliverables."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Cohort & Renewal Context",
    "## ARR Bridge & Retention Metrics",
    "## Renewal Calendar (T-120 to T-30)",
    "## Risk-Tier Routing Table",
    "## Renewal Proposal Checklist",
]

PLACEHOLDERS = ("[$TBD]", "[TBD%]", "[TBD]", "[YYYY-MM-DD]", "[Cohort or Account Name]")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_money(section: str, label: str) -> float | None:
    m = re.search(rf"\*\*{re.escape(label)}\*\*\s*\|\s*\$?([0-9,]+(?:\.[0-9]+)?)", section, re.I)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def parse_pct(section: str, label: str) -> float | None:
    m = re.search(rf"\*\*{re.escape(label)}\*\*\s*\|\s*([0-9]+(?:\.[0-9]+)?)\s*%", section, re.I)
    if not m:
        return None
    return float(m.group(1))


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-output.py <path/to/deliverable.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []

    if len(text.strip()) < 1000:
        errors.append("Deliverable too short (<1000 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    ctx = extract_section(text, "## Cohort & Renewal Context")
    ren_m = re.search(r"Renewal Date[^\n]*(20\d{2}-\d{2}-\d{2})", ctx, re.I)
    renewal_date = date.fromisoformat(ren_m.group(1)) if ren_m else None
    if not renewal_date:
        errors.append("Cohort & Renewal Context must include Renewal Date (YYYY-MM-DD).")

    opt_m = re.search(r"Opt-Out Deadline[^\n]*(20\d{2}-\d{2}-\d{2})", ctx, re.I)
    if not opt_m:
        errors.append("Cohort & Renewal Context must include Auto-Renewal Opt-Out Deadline (YYYY-MM-DD).")

    if "new-logo" not in text.lower() or "excluded" not in text.lower():
        errors.append("Deliverable must explicitly confirm new-logo ARR is excluded from NDR.")

    bridge = extract_section(text, "## ARR Bridge & Retention Metrics")
    start_arr = parse_money(bridge, "Starting ARR")
    churn = parse_money(bridge, "Churn")
    contraction = parse_money(bridge, "Contraction")
    expansion = parse_money(bridge, "Expansion")
    end_arr = parse_money(bridge, "Ending ARR")
    stated_grr = parse_pct(bridge, "GRR")
    stated_ndr = parse_pct(bridge, "NDR")

    if None in (start_arr, churn, contraction, expansion, end_arr, stated_grr, stated_ndr):
        errors.append("ARR Bridge must include numeric Starting ARR, Churn, Contraction, Expansion, Ending ARR, GRR %, and NDR %.")
    elif start_arr <= 0:
        errors.append("Starting ARR must be > 0.")
    else:
        expected_end = start_arr - churn - contraction + expansion
        if abs(expected_end - end_arr) > 1.0:
            errors.append(f"Ending ARR mismatch: expected {expected_end:.2f}, stated {end_arr:.2f}.")
        expected_grr = ((start_arr - churn - contraction) / start_arr) * 100.0
        expected_ndr = ((start_arr - churn - contraction + expansion) / start_arr) * 100.0
        if abs(expected_grr - stated_grr) > 0.1:
            errors.append(f"GRR mismatch >0.1pp: recomputed {expected_grr:.2f}%, stated {stated_grr:.2f}%.")
        if abs(expected_ndr - stated_ndr) > 0.1:
            errors.append(f"NDR mismatch >0.1pp: recomputed {expected_ndr:.2f}%, stated {stated_ndr:.2f}%.")

    cal = extract_section(text, "## Renewal Calendar (T-120 to T-30)")
    window_dates: list[tuple[str, date]] = []
    for win in ("T-120", "T-90", "T-60", "T-30"):
        line = next((l for l in cal.splitlines() if win in l and "|" in l), "")
        if not line:
            errors.append(f"Renewal Calendar missing {win} row.")
            continue
        dm = DATE_RE.search(line)
        if not dm:
            errors.append(f"Renewal Calendar {win} row missing YYYY-MM-DD target date.")
        else:
            d = date.fromisoformat(dm.group(1))
            window_dates.append((win, d))
            if renewal_date and d >= renewal_date:
                errors.append(f"Milestone {win} ({d}) must occur before Renewal Date ({renewal_date}).")

    for i in range(len(window_dates) - 1):
        w1, d1 = window_dates[i]
        w2, d2 = window_dates[i + 1]
        if d1 >= d2:
            errors.append(f"Renewal Calendar ordering invalid: {w1} ({d1}) must be before {w2} ({d2}).")

    if errors:
        print("Renewal & NDR check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Renewal & NDR deliverable passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
