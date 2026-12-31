#!/usr/bin/env python3
"""Validate Analyst Relations deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Non-Endorsement & Independence Statement",
    "## 12-Month Analyst Coverage & Relevance-Tier Map",
    "## Briefing vs. Inquiry Protocol",
    "## 10-Slide Briefing Narrative Outline",
    "## Inquiry Q&A Prep Sheet",
    "## Post-Briefing Feedback Log",
]

PLACEHOLDERS = ("[TBD]", "[YYYY-MM-DD]", "[Company / Product — Hypothetical]", "[Analyst, Firm]")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(rf"^{re.escape(heading)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_h = re.search(r"^##\s+", text[start:], re.M)
    return text[start : start + next_h.start()].strip() if next_h else text[start:].strip()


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

    non_end = extract_section(text, "## Non-Endorsement & Independence Statement")
    if not re.search(r"not endorse|non-endorsement|independent", non_end, re.I):
        errors.append("Non-Endorsement & Independence Statement must explicitly state analysts do not endorse vendors.")

    proto = extract_section(text, "## Briefing vs. Inquiry Protocol")
    if "briefing" not in proto.lower() or "inquiry" not in proto.lower():
        errors.append("Briefing vs. Inquiry Protocol must explicitly distinguish Briefing vs Inquiry.")

    slides_sec = extract_section(text, "## 10-Slide Briefing Narrative Outline")
    slide_items = re.findall(r"^\s*(\d+)\.\s+", slides_sec, re.M)
    if not slide_items:
        errors.append("10-Slide Briefing Narrative Outline must list numbered slides.")
    elif len(slide_items) > 10 or any(int(n) > 10 for n in slide_items):
        errors.append(f"Briefing outline exceeds 10 slides (found {len(slide_items)} slides).")

    qa_sec = extract_section(text, "## Inquiry Q&A Prep Sheet")
    if not re.search(r"\b20\d{2}-\d{2}-\d{2}\b|\b20\d{2}-Q[1-4]\b", qa_sec):
        errors.append("Inquiry Q&A Prep Sheet must include dated citations (YYYY-MM-DD or YYYY-QN).")

    for label in ("GA", "Committed-Dated", "Exploratory"):
        if label not in qa_sec:
            errors.append(f"Inquiry Q&A Prep Sheet must use explicit roadmap label: {label}")

    if errors:
        print("Analyst Relations check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Analyst Relations deliverable passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
