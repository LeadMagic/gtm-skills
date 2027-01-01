#!/usr/bin/env python3
"""Tier-2 semantic validator for linkedin-ads-playbook deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Audience Architecture & ABM Tiering",
    "## Campaign & Format Mix",
    "## Penetration & Frequency Guardrails",
    "## Insight Tag, CAPI & Offline Conversion Sync (li_fat_id)",
    "## 35-Point Audit Summary & Action Plan",
    "## Launch & Governance Checklist",
]

PLACEHOLDERS = (
    "[company name",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[$monthly budget]",
    "[audience size]",
    "[target reach]",
    "[penetration%]",
    "[score%]",
    "[action 1]",
    "tbd",
    "todo",
)


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def has_substantive_content(body: str) -> bool:
    lines = []
    for raw in body.splitlines():
        s = raw.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        if s:
            lines.append(s)
    return len(" ".join(lines)) >= 20


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-output.py <path/to/deliverable.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < 1000:
        errors.append("Deliverable too short (<1000 chars); cannot be a hollow skeleton.")

    for tok in PLACEHOLDERS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z$][^\]\n]{2,40}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)}).")

    for sec in REQUIRED_SECTIONS:
        body = extract_section(text, sec)
        if not body:
            errors.append(f"Missing or empty required section: {sec}")
        elif not has_substantive_content(body):
            errors.append(f"Hollow or boilerplate-only section: {sec}")

    # Domain rule 1: Never recommend legacy Text Ads
    for m in re.finditer(r"\btext ads?\b", lower):
        ctx_window = lower[max(0, m.start() - 35) : min(len(lower), m.end() + 25)]
        if not any(neg in ctx_window for neg in ("never", "zero", "no ", "exclude", "avoid", "forbidden", "without")):
            errors.append("Legacy 'Text Ads' recommendation detected; use Thought Leader, Document, Single Image, Video, or Lead Gen Forms.")
            break

    # Domain rule 2: Penetration & frequency numbers and reconciliation
    pf_sec = extract_section(text, "## Penetration & Frequency Guardrails")
    if pf_sec:
        aud_m = re.search(r"Target Audience Size:\*?\*?\s*([0-9,]+)", pf_sec, re.I)
        reach_m = re.search(r"30-Day Reach Target:\*?\*?\s*([0-9,]+)\s*\(([0-9]+(?:\.[0-9]+)?)%", pf_sec, re.I)
        freq_m = re.search(r"Frequency Band:\*?\*?\s*([0-9]+(?:\.[0-9]+)?)", pf_sec, re.I)
        if not (aud_m and reach_m and freq_m):
            errors.append("Penetration & Frequency Guardrails must include numeric Target Audience Size, Reach (with %), and Frequency Band.")
        else:
            aud = float(aud_m.group(1).replace(",", ""))
            reach = float(reach_m.group(1).replace(",", ""))
            stated_pct = float(reach_m.group(2))
            if aud <= 0:
                errors.append("Target Audience Size must be > 0.")
            else:
                calc_pct = (reach / aud) * 100.0
                if abs(calc_pct - stated_pct) > 1.5:
                    errors.append(f"Penetration % mismatch: {reach:.0f}/{aud:.0f} = {calc_pct:.1f}%, stated {stated_pct:.1f}%.")

    # Domain rule 3: CAPI + li_fat_id offline conversion coverage
    capi_sec = extract_section(text, "## Insight Tag, CAPI & Offline Conversion Sync (li_fat_id)").lower()
    if capi_sec:
        if "capi" not in capi_sec or "li_fat_id" not in capi_sec:
            errors.append("Tracking section must explicitly specify both LinkedIn CAPI and li_fat_id offline sync.")

    if errors:
        print("LinkedIn Ads Playbook check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: linkedin-ads-playbook deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
