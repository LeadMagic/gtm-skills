#!/usr/bin/env python3
"""Validate Earned Media PR deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Newsworthiness Angle Scorecard",
    "## Media & Beat Target Map (Public Channels Only)",
    "## Embargo vs. Exclusivity Protocol",
    "## Reporter Pitch (<= 150 Words) & Subject Lines",
    "## Press / News Announcement Skeleton",
    "## Newsjacking Rubric & Spokesperson Approval Flow",
]

PLACEHOLDERS = ("[TBD]", "[Announcement / Campaign — Hypothetical]", "[Outlet 1]", "[https://example.com/tips]")
HYPE_SUPERLATIVES = (
    "revolutionary",
    "world-class",
    "game-changing",
    "best-in-class",
    "seamless",
)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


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

    lower = text.lower()
    for word in HYPE_SUPERLATIVES:
        if re.search(rf"\b{re.escape(word)}\b", lower):
            errors.append(f"Hype superlative rejected: '{word}'. Replace with concrete proof.")

    target_map = extract_section(text, "## Media & Beat Target Map (Public Channels Only)")
    if EMAIL_RE.search(target_map):
        errors.append("Media Target Map must not contain personal/direct email addresses; use public contact URLs.")
    if "https://" not in target_map:
        errors.append("Media Target Map must include public https:// contact-channel URLs.")

    emb_sec = extract_section(text, "## Embargo vs. Exclusivity Protocol")
    if "embargo" not in emb_sec.lower() or "exclusiv" not in emb_sec.lower():
        errors.append("Embargo vs. Exclusivity Protocol must explicitly distinguish embargo vs exclusivity.")

    pitch_sec = extract_section(text, "## Reporter Pitch (<= 150 Words) & Subject Lines")
    pitch_m = re.search(r"<!--\s*PITCH_START\s*-->(.*?)<!--\s*PITCH_END\s*-->", pitch_sec, re.S)
    if not pitch_m:
        errors.append("Reporter Pitch section must wrap pitch body in <!-- PITCH_START --> ... <!-- PITCH_END -->.")
    else:
        pitch_body = pitch_m.group(1).strip()
        words = [w for w in re.split(r"\s+", pitch_body) if w]
        if not words:
            errors.append("Pitch body is empty.")
        elif len(words) > 150:
            errors.append(f"Pitch body exceeds 150-word limit ({len(words)} words).")
        if not re.search(r"\d", pitch_body):
            errors.append("Pitch body must include at least one verifiable numeric proof point.")
        if not re.search(r"interview|brief|dataset|embargo|demo|report|offer", pitch_body, re.I):
            errors.append("Pitch body must include a concrete asset or interview offer.")

    if errors:
        print("Earned Media PR check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: Earned Media PR deliverable passed all deterministic checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
