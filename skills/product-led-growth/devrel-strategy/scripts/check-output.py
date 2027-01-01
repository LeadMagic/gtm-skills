#!/usr/bin/env python3
"""Validate a completed devrel-strategy deliverable."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## DevRel Charter & Business-Goal Alignment",
    "## 3-North-Star vs. Vanity-Metric Firewall",
    "## 5-Stage Developer Journey Drop-Off Audit",
    "## Docs-Led & Learn-in-Public Technical Artifact Calendar",
    "## 30/60/365-Day Rollout Plan",
    "## Quality Check",
]
NORTH_STARS = ["active dev users", "time-to-value", "revenue influence"]
JOURNEY_STAGES = ["discover", "evaluate", "learn", "build", "scale"]
MIN_CHARS = 1000
PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[event_name]",
    "[baseline]",
    "[target]",
    "[exit metric]",
    "tbd",
    "todo",
)


def section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip().startswith(heading):
            start = idx + 1
            break
    if start is None:
        return ""
    body_lines: list[str] = []
    in_code = False
    for line in lines[start:]:
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^#{1,2}\s+\S", line):
            break
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def has_substantive_content(body: str) -> bool:
    cleaned: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        if s:
            cleaned.append(s)
    return len(" ".join(cleaned)) >= 20


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else None
    if not path or not path.is_file():
        print("Usage: check-output.py path/to/deliverable.md")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    errors: list[str] = []

    if len(text.strip()) < MIN_CHARS:
        errors.append(f"Deliverable too short ({len(text.strip())} < {MIN_CHARS} chars)")

    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        errors.append("Missing required sections: " + ", ".join(missing))

    empty = [
        s
        for s in REQUIRED_SECTIONS
        if s in text and not has_substantive_content(section_body(text, s))
    ]
    if empty:
        errors.append("Empty or boilerplate-only sections: " + ", ".join(empty))

    ns_body = section_body(text, "## 3-North-Star vs. Vanity-Metric Firewall").lower()
    missing_ns = [ns for ns in NORTH_STARS if ns not in ns_body]
    if missing_ns:
        errors.append("Missing North Star metrics: " + ", ".join(missing_ns))
    if "vanity" not in ns_body or "firewall" not in ns_body:
        errors.append("Missing Vanity-Metric Firewall governance rules")

    journey_body = section_body(text, "## 5-Stage Developer Journey Drop-Off Audit").lower()
    positions = [journey_body.find(stage) for stage in JOURNEY_STAGES]
    if any(p == -1 for p in positions) or positions != sorted(positions):
        errors.append(
            "5-Stage Developer Journey must contain Discover -> Evaluate -> Learn -> Build -> Scale in order"
        )

    plan_body = section_body(text, "## 30/60/365-Day Rollout Plan").lower()
    for horizon in ("30", "60", "365"):
        if horizon not in plan_body:
            errors.append(f"30/60/365 rollout plan missing Day {horizon} milestone")
    if "owner" not in plan_body:
        errors.append("30/60/365 rollout plan must specify owners")

    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in lower]
    if found_placeholders:
        errors.append("Unfilled placeholders found: " + ", ".join(found_placeholders))

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,45}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)})")

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1

    print(
        f"OK: devrel-strategy deliverable validated ({len(text.strip())} chars, "
        "3 North Stars, 5 ordered journey stages, 30/60/365 plan)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
