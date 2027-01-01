#!/usr/bin/env python3
"""Tier-2 semantic validator for reddit-gtm deliverables."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Subreddit Vetting Matrix",
    "## Identity, Disclosure & Anti-Astroturfing Policy",
    "## Value-First Contribution Playbook & 9:1 Cadence",
    "## LLM Citation & Thread Capture Plan",
    "## Brand-Mention Triage & De-Escalation SLA",
    "## Self-Reported Attribution & Measurement Plan",
    "## Quality Check",
]

PLACEHOLDER_TOKENS = (
    "[company or product name]",
    "[owner name]",
    "[yyyy-mm-dd]",
    "[target buyer persona",
    "[r/subreddit_",
    "[insert ",
    "tbd",
    "todo",
)

ASTROTURF_ALLOW_NEGATION = re.compile(
    r"(prohibit|ban|forbid|never|zero|no\s+|without\s+|reject|disallow|against)",
    re.IGNORECASE,
)
ASTROTURF_TACTIC_PATTERNS = (
    ("sockpuppet", re.compile(r"\bsock\s*puppet\w*", re.IGNORECASE)),
    ("burner account", re.compile(r"\bburner\s+account\w*", re.IGNORECASE)),
    ("aged account purchase", re.compile(r"\b(buy|purchase|warm\s*up)\s+aged\s+account\w*", re.IGNORECASE)),
    ("undisclosed shill", re.compile(r"\b(undisclosed|covert|secret)\s+(employee|shill|promo)", re.IGNORECASE)),
    ("vote manipulation", re.compile(r"\b(upvote\s+brigad\w*|coordinated\s+upvot\w*|vote\s+manipulat\w*)", re.IGNORECASE)),
    ("ban evasion", re.compile(r"\bban\s+evasion\b", re.IGNORECASE)),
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
        if not in_code and re.match(r"^##\s+\S", line):
            break
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def has_substantive_content(body: str) -> bool:
    cleaned: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        if s:
            cleaned.append(s)
    return len(" ".join(cleaned)) >= 25


def count_table_rows(body: str) -> int:
    rows = 0
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        rows += 1
    return max(0, rows - 1)


def detect_astroturfing_endorsement(text: str) -> list[str]:
    violations: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        for label, pat in ASTROTURF_TACTIC_PATTERNS:
            if pat.search(stripped) and not ASTROTURF_ALLOW_NEGATION.search(stripped):
                violations.append(
                    f"Endorses prohibited Reddit tactic ({label}) without explicit prohibition: {stripped[:100]}"
                )
    return violations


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
        errors.append(f"Deliverable too short ({len(text.strip())} < 1000 chars).")

    for tok in PLACEHOLDER_TOKENS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z][^\]\n]{3,45}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)}).")

    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        errors.append("Missing required sections: " + ", ".join(missing))

    empty = [s for s in REQUIRED_SECTIONS if s in text and not has_substantive_content(section_body(text, s))]
    if empty:
        errors.append("Empty or hollow sections: " + ", ".join(empty))

    matrix = section_body(text, "## Subreddit Vetting Matrix")
    matrix_rows = count_table_rows(matrix)
    if matrix_rows < 4:
        errors.append(f"Subreddit Vetting Matrix must include >=4 vetted subreddits (found {matrix_rows}).")
    if not any(tier in matrix for tier in ("Go", "Caution", "Skip")):
        errors.append("Subreddit Vetting Matrix must classify subreddits as Go, Caution, or Skip.")

    policy = section_body(text, "## Identity, Disclosure & Anti-Astroturfing Policy").lower()
    if "disclos" not in policy:
        errors.append("Identity policy must require explicit affiliation disclosure.")
    if not any(w in policy for w in ("sockpuppet", "astroturf", "burner", "vote manipulation")):
        errors.append("Identity policy must explicitly prohibit sockpuppets/astroturfing/burner accounts.")

    errors.extend(detect_astroturfing_endorsement(text))

    play = section_body(text, "## Value-First Contribution Playbook & 9:1 Cadence").lower()
    if "9:1" not in play and "9 to 1" not in play:
        errors.append("Contribution playbook must specify the 9:1 value-to-mention ratio.")

    attr = section_body(text, "## Self-Reported Attribution & Measurement Plan").lower()
    if "how did you hear" not in attr and "self-reported" not in attr:
        errors.append("Attribution plan must include self-reported attribution ('How did you hear about us?').")

    if errors:
        print("Reddit GTM check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: reddit-gtm deliverable validated ({len(text.strip())} chars, {matrix_rows} subreddits).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
