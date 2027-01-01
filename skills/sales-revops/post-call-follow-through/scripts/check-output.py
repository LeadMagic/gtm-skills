#!/usr/bin/env python3
"""Tier-2 semantic validator for post-call-follow-through deliverables."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Call Metadata & Outcome Classification",
    "## Buyer-Facing Recap Email",
    "## Reviewable CRM Field Diff",
    "## Action Items & Commitment Ledger Update",
    "## Internal Handoff & Risk Notes",
]

PLACEHOLDERS = (
    "[Account Name]",
    "[YYYY-MM-DD]",
    "[Owner Name]",
    "[First Name]",
    "[Sender Name]",
    "[Current value or Blank]",
    "[Proposed value]",
    "[Specific deliverable]",
    "[MM:SS",
)

VALID_OUTCOMES = ("advance", "hold", "stalled", "disqualified")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
EVIDENCE_RE = re.compile(r"(\b\d{1,2}:\d{2}\b|\"[^\"]{3,}\"|'[^']{3,}')")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_table_rows(section: str) -> list[list[str]]:
    rows = []
    for line in section.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c or "---") for c in cells):
            continue
        rows.append(cells)
    return rows[1:] if len(rows) > 1 else []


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

    if len(text.strip()) < 600:
        errors.append("Deliverable too short (<600 chars); cannot be a hollow skeleton.")

    for marker in PLACEHOLDERS:
        if marker in text:
            errors.append(f"Unfilled template placeholder found: {marker}")

    for sec in REQUIRED_SECTIONS:
        if not extract_section(text, sec):
            errors.append(f"Missing or empty required section: {sec}")

    meta = extract_section(text, "## Call Metadata & Outcome Classification")
    if meta:
        if not any(out in meta.lower() for out in VALID_OUTCOMES):
            errors.append("Call Metadata must classify outcome as Advance, Hold, Stalled, or Disqualified.")

    recap = extract_section(text, "## Buyer-Facing Recap Email")
    if recap:
        if "subject:" not in recap.lower():
            errors.append("Buyer-Facing Recap Email must include a Subject line.")
        if "hope this email finds you well" in recap.lower() or "just checking in" in recap.lower():
            errors.append("Buyer-Facing Recap Email contains AI-slop opener.")

    diff_sec = extract_section(text, "## Reviewable CRM Field Diff")
    diff_rows = parse_table_rows(diff_sec)
    if not diff_rows:
        errors.append("Reviewable CRM Field Diff must include at least one populated diff row.")
    else:
        for i, row in enumerate(diff_rows, start=1):
            if len(row) < 5 or not row[0] or not row[3] or not row[4]:
                errors.append(f"CRM Diff row {i} must include Object.Field, Current, Proposed, Action, and Transcript Evidence.")

    actions_sec = extract_section(text, "## Action Items & Commitment Ledger Update")
    action_rows = parse_table_rows(actions_sec)
    if not action_rows:
        errors.append("Action Items & Commitment Ledger Update must contain at least one action item row.")
    else:
        for i, row in enumerate(action_rows, start=1):
            if len(row) < 7:
                errors.append(f"Action item row {i} missing required columns (ID | Owner | Side | Action | Due Date | Status | Transcript Evidence).")
                continue
            owner, due_str, evidence = row[1], row[4], row[6]
            if not owner or owner.lower() in {"tbd", "unassigned", "team", "n/a"}:
                errors.append(f"Action item row {i} missing named Owner.")
            dm = DATE_RE.search(due_str)
            if not dm:
                errors.append(f"Action item row {i} missing ISO YYYY-MM-DD Due Date.")
            else:
                try:
                    date.fromisoformat(dm.group(1))
                except ValueError:
                    errors.append(f"Action item row {i} has invalid Due Date '{dm.group(1)}'.")
            if not EVIDENCE_RE.search(evidence):
                errors.append(f"Action item row {i} missing transcript evidence reference (timestamp MM:SS or verbatim quote).")

    if errors:
        print("Post-Call Follow-Through check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Post-Call Follow-Through deliverable passed all Tier-2 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
