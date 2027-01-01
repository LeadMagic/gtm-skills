#!/usr/bin/env python3
"""Validate URLs in CSV/text/Markdown against UTM governance policy using stdlib urllib.parse only."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

DEFAULT_POLICY = Path(__file__).resolve().parent.parent / "assets" / "utm-governance-policy.json"
URL_RE = re.compile(r"https?://[^\s,\"'<>\]\)]+")


def load_policy(path: Path) -> dict:
    if not path.is_file():
        raise ValueError(f"Policy file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Policy file is empty: {path}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed policy JSON: {exc}") from exc
    for key in ("required_params", "param_regex", "allowed_mediums"):
        if key not in data:
            raise ValueError(f"Policy JSON missing required key: {key}")
    return data


def extract_urls(path: Path) -> list[str]:
    if not path.is_file():
        raise ValueError(f"Input file not found: {path}")
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    if not raw:
        raise ValueError(f"Input file is empty: {path}")

    urls: list[str] = []
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                raise ValueError("CSV input missing header row.")
            url_cols = [c for c in reader.fieldnames if c and "url" in c.lower()]
            for row in reader:
                targets = [row[c] for c in url_cols if row.get(c)] if url_cols else list(row.values())
                for cell in targets:
                    if cell:
                        urls.extend(URL_RE.findall(cell))
    else:
        urls = URL_RE.findall(raw)

    cleaned = [u.rstrip(".,;:") for u in urls]
    if not cleaned:
        raise ValueError(f"No HTTP/HTTPS URLs found in {path}")
    return cleaned


def validate_url(url: str, policy: dict) -> list[str]:
    issues: list[str] = []
    parts = urlsplit(url)
    if not parts.scheme or not parts.netloc:
        return ["Invalid URL structure"]

    pairs = parse_qsl(parts.query, keep_blank_values=True)
    counts = Counter(k for k, _ in pairs)
    dups = sorted(k for k, c in counts.items() if c > 1)
    if dups:
        issues.append(f"Duplicate query params: {dups}")

    params = dict(pairs)
    param_re = re.compile(policy["param_regex"])
    allowed_mediums = set(policy["allowed_mediums"])
    forbidden_pii = set(policy.get("forbidden_pii_params", []))

    for pii in sorted(forbidden_pii & set(params.keys())):
        issues.append(f"Forbidden PII query param '{pii}'")

    for req in policy["required_params"]:
        val = params.get(req, "").strip()
        if not val:
            issues.append(f"Missing or empty required param '{req}'")
        elif not param_re.match(val):
            issues.append(f"Param '{req}={val}' violates regex {policy['param_regex']}")

    for opt in policy.get("optional_params", []):
        if opt in params:
            val = params[opt].strip()
            if not val:
                issues.append(f"Empty optional param '{opt}'")
            elif not param_re.match(val):
                issues.append(f"Param '{opt}={val}' violates regex {policy['param_regex']}")

    med = params.get("utm_medium", "").strip()
    if med and med not in allowed_mediums:
        issues.append(f"utm_medium='{med}' not in allowed_mediums {sorted(allowed_mediums)}")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate URLs in CSV/text/Markdown against UTM governance policy."
    )
    parser.add_argument("input_file", help="Path to CSV, text, or Markdown file containing URLs")
    parser.add_argument("--policy", default=str(DEFAULT_POLICY), help="Path to UTM governance policy JSON")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    try:
        policy = load_policy(Path(args.policy))
        urls = extract_urls(Path(args.input_file))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    results = []
    violation_count = 0
    for u in urls:
        issues = validate_url(u, policy)
        if issues:
            violation_count += 1
        results.append({"url": u, "valid": len(issues) == 0, "issues": issues})

    payload = {
        "urls_checked": len(results),
        "violations": violation_count,
        "all_valid": violation_count == 0,
        "results": results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"UTM Validator: checked {len(results)} URL(s), {violation_count} violation(s)")
        for r in results:
            status = "PASS" if r["valid"] else "FAIL"
            print(f"  [{status}] {r['url']}")
            for iss in r["issues"]:
                print(f"         - {iss}")

    return 0 if violation_count == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
