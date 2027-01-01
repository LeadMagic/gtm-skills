#!/usr/bin/env python3
"""Tier-2 semantic validator for tracking-plan deliverables."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

REQUIRED_SECTIONS = [
    "## Context",
    "## Summary",
    "## Core output",
    "## Frameworks Applied",
    "## Quality check",
    "## Next steps",
]

PLACEHOLDER_TOKENS = (
    "[company]",
    "[company or product name]",
    "[x.y]",
    "[date]",
    "[name]",
    "[field]",
    "[value]",
    "[one paragraph:",
    "[yyyy-mm-dd]",
    "[owner]",
    "x%",
    "y%",
    "tbd",
    "todo",
)

POLICY_PATH = Path(__file__).resolve().parent.parent / "assets" / "utm-governance-policy.json"
URL_RE = re.compile(r"https?://[^\s,\"'<>\]\)]+")


def section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip() == heading:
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
    cleaned_lines: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("<!--") or re.match(r"^\|[-:\s|]+\|$", s):
            continue
        s = re.sub(r"^-\s*\[[ xX]\]\s*", "", s)
        s = re.sub(r"^-\s*\*\*[^*]+:\*\*\s*$", "", s)
        s = re.sub(r"^-\s*[^:]+:\s*$", "", s)
        s = re.sub(r"^\d+\.\s*$", "", s)
        if s:
            cleaned_lines.append(s)
    return len(" ".join(cleaned_lines)) >= 20


def validate_embedded_urls(text: str) -> list[str]:
    urls = [u.rstrip(".,;:") for u in URL_RE.findall(text)]
    if not urls or not POLICY_PATH.is_file():
        return []
    policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    param_re = re.compile(policy["param_regex"])
    allowed_mediums = set(policy["allowed_mediums"])
    errs: list[str] = []

    for u in urls:
        parts = urlsplit(u)
        if "utm_" not in parts.query:
            continue
        pairs = parse_qsl(parts.query, keep_blank_values=True)
        counts = Counter(k for k, _ in pairs)
        dups = [k for k, c in counts.items() if c > 1]
        if dups:
            errs.append(f"Embedded URL has duplicate UTM params {dups}: {u}")
        params = dict(pairs)
        for req in policy["required_params"]:
            val = params.get(req, "").strip()
            if not val:
                errs.append(f"Embedded URL missing '{req}': {u}")
            elif not param_re.match(val):
                errs.append(f"Embedded URL param '{req}={val}' fails lowercase regex: {u}")
        med = params.get("utm_medium", "").strip()
        if med and med not in allowed_mediums:
            errs.append(f"Embedded URL utm_medium='{med}' not allowed: {u}")
    return errs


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

    if len(text.strip()) < 900:
        errors.append("Deliverable too short (<900 chars); cannot be a hollow skeleton.")

    for tok in PLACEHOLDER_TOKENS:
        if tok in lower:
            errors.append(f"Unfilled template placeholder found: {tok}")

    stripped_checks = re.sub(r"\[[ xX]\]", "", text)
    bracket_prompts = re.findall(r"\[[A-Za-z$][^\]\n]{2,40}\]", stripped_checks)
    if len(bracket_prompts) >= 3:
        errors.append(f"Too many unfilled bracket placeholders ({len(bracket_prompts)}).")

    for sec in REQUIRED_SECTIONS:
        body = section_body(text, sec)
        if not body:
            errors.append(f"Missing or empty required section: {sec}")
        elif not has_substantive_content(body):
            errors.append(f"Hollow or boilerplate-only section: {sec}")

    # Domain checks inside Core output
    core = section_body(text, "## Core output").lower()
    if core:
        for req_term in ("consent", "server-side", "utm_source", "utm_medium", "utm_campaign"):
            if req_term not in core:
                errors.append(f"Core output missing required governance element: '{req_term}'")

        # Check PLG funnel percentages are valid (0-100) and non-placeholder
        funnel_rows = [
            l for l in core.splitlines()
            if "→" in l and "%" in l and "|" in l
        ]
        if not funnel_rows:
            errors.append("Core output must include PLG funnel metrics with numeric percentages.")
        for row in funnel_rows:
            pcts = [float(p) for p in re.findall(r"([0-9]+(?:\.[0-9]+)?)\s*%", row)]
            if len(pcts) < 2:
                errors.append(f"Funnel row missing Current and Target %: {row}")
            elif any(p < 0 or p > 100 for p in pcts):
                errors.append(f"Funnel percentage out of [0, 100] range: {row}")

    # Embedded UTM URL validation
    errors.extend(validate_embedded_urls(text))

    if errors:
        print("Tracking Plan check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: tracking-plan deliverable validated ({len(text.strip())} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
