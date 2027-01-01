#!/usr/bin/env python3
"""Validate Mutual Action Plan deliverables."""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Plan Header",
    "## Value Summary Box",
    "## Mutual Milestone Table",
    "## Paper-Process Swimlane",
    "## Open Risks & Cadence",
]

PLACEHOLDERS = ("[TBD]", "[Account Name]", "[YYYY-MM-DD]", "[Opportunity Name]")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


def parse_date(val: str) -> date | None:
    m = DATE_RE.search(val)
    if not m:
        return None
    try:
        return date.fromisoformat(m.group(1))
    except ValueError:
        return None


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

    header = extract_section(text, "## Plan Header")
    if "Last Confirmed Date" not in header or not DATE_RE.search(header.split("Last Confirmed Date", 1)[-1].splitlines()[0]):
        errors.append("Plan Header must include a dated Last Confirmed Date (YYYY-MM-DD).")

    sig_match = re.search(r"Target Signature Date[^\n]*(20\d{2}-\d{2}-\d{2})", header)
    target_sig = date.fromisoformat(sig_match.group(1)) if sig_match else None
    if not target_sig:
        errors.append("Plan Header must include Target Signature Date (YYYY-MM-DD).")

    milestones: dict[str, tuple[date, date, list[str]]] = {}
    paper_tracks_seen: set[str] = set()

    for sec_name in ("## Mutual Milestone Table", "## Paper-Process Swimlane"):
        sec_body = extract_section(text, sec_name)
        rows = [
            line for line in sec_body.splitlines()
            if line.strip().startswith("|") and not re.match(r"^\|\s*(ID|---)", line.strip())
        ]
        if not rows:
            errors.append(f"{sec_name} must contain at least one milestone row.")
            continue
        for row in rows:
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cells) < 9:
                errors.append(f"Malformed milestone row (expected 9 columns): {row}")
                continue
            mid, name, start_s, due_s, deps_s, buyer_own, seller_own, evidence, _status = cells[:9]
            start_d = parse_date(start_s)
            due_d = parse_date(due_s)
            if not start_d or not due_d:
                errors.append(f"Milestone {mid} missing valid YYYY-MM-DD start or due date.")
            elif start_d > due_d:
                errors.append(f"Milestone {mid} start date {start_d} is after due date {due_d}.")
            for own_label, own_val in (("Buyer Owner", buyer_own), ("Seller Owner", seller_own)):
                if not own_val or re.search(r"\b(tbd|unknown|none)\b", own_val, re.I):
                    errors.append(f"Milestone {mid} has invalid {own_label}: {own_val!r}")
            if not evidence or re.search(r"\btbd\b", evidence, re.I):
                errors.append(f"Milestone {mid} missing concrete Exit Evidence.")

            deps = [d.strip() for d in deps_s.split(",") if d.strip() and d.strip().lower() != "none"]
            if mid in deps:
                errors.append(f"Milestone {mid} has self-referential circular dependency.")
            if start_d and due_d:
                milestones[mid] = (start_d, due_d, deps)

            lower_name = name.lower()
            for track in ("security", "privacy", "legal", "procurement", "signature"):
                if track in lower_name:
                    paper_tracks_seen.add(track)
                    if target_sig and due_d and track != "signature" and due_d > target_sig:
                        errors.append(
                            f"Paper-process track '{name}' due date {due_d} is after Target Signature Date {target_sig}."
                        )

    for track in ("security", "privacy", "legal", "procurement", "signature"):
        if track not in paper_tracks_seen:
            errors.append(f"Paper-Process Swimlane missing '{track}' milestone.")

    # Dependency ordering & cycle check
    for mid, (start_d, due_d, deps) in milestones.items():
        for dep in deps:
            if dep in milestones:
                dep_start, dep_due, dep_deps = milestones[dep]
                if mid in dep_deps:
                    errors.append(f"Circular dependency between {mid} and {dep}.")
                if dep_due > due_d or (dep_due == due_d and dep_start > start_d):
                    errors.append(f"Dependency inversion: {mid} ({due_d}) depends on {dep} ({dep_due}).")

    if errors:
        print("Mutual Action Plan check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Mutual Action Plan passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
