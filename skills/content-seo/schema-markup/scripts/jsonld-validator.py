#!/usr/bin/env python3
"""Extract and validate JSON-LD blocks against Schema.org type rules."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_RULES = {
    "required_context": "schema.org",
    "types": {
        "Organization": ["name", "url"],
        "WebSite": ["name", "url"],
        "SoftwareApplication": ["name", "applicationCategory", "operatingSystem"],
        "Product": ["name"],
        "Offer": ["price", "priceCurrency"],
        "Article": ["headline"],
        "TechArticle": ["headline"],
        "BreadcrumbList": ["itemListElement"],
        "VideoObject": ["name", "thumbnailUrl", "uploadDate"],
        "Dataset": ["name", "description"],
    },
}

SCRIPT_RE = re.compile(
    r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>([\s\S]*?)</script>',
    re.IGNORECASE,
)
FENCE_RE = re.compile(
    r"```(?:json|json-ld|jsonld)?\s*\n([\s\S]*?)\n```",
    re.IGNORECASE,
)


def extract_blocks(text: str) -> list[str]:
    blocks = [m.strip() for m in SCRIPT_RE.findall(text) if m.strip()]
    if not blocks:
        blocks = [m.strip() for m in FENCE_RE.findall(text) if m.strip()]
    return blocks


def validate_node(node: object, rules: dict[str, object], block_idx: int, errors: list[str]) -> int:
    if not isinstance(node, dict):
        return 0
    nodes_checked = 0
    type_rules: dict[str, list[str]] = rules.get("types", {})  # type: ignore[assignment]
    t_val = node.get("@type")
    if t_val:
        nodes_checked += 1
        t_list = t_val if isinstance(t_val, list) else [t_val]
        for t in t_list:
            req_fields = type_rules.get(str(t), [])
            missing = [f for f in req_fields if f not in node or node[f] in ("", None, [])]
            if missing:
                errors.append(
                    f"Block #{block_idx} (@type={t}): missing required properties: {', '.join(missing)}"
                )
    for val in node.values():
        if isinstance(val, dict):
            nodes_checked += validate_node(val, rules, block_idx, errors)
        elif isinstance(val, list):
            for item in val:
                if isinstance(item, dict):
                    nodes_checked += validate_node(item, rules, block_idx, errors)
    return nodes_checked


def validate_document(text: str, rules: dict[str, object]) -> tuple[list[dict[str, object]], list[str]]:
    blocks = extract_blocks(text)
    errors: list[str] = []
    summaries: list[dict[str, object]] = []
    if not blocks:
        errors.append("No JSON-LD <script type='application/ld+json'> or fenced json blocks found.")
        return summaries, errors

    req_ctx = str(rules.get("required_context", "schema.org")).lower()
    for idx, raw in enumerate(blocks, start=1):
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"Block #{idx}: invalid JSON syntax: {exc}")
            continue

        if not isinstance(parsed, dict):
            errors.append(f"Block #{idx}: top-level JSON-LD must be a JSON object")
            continue

        ctx = str(parsed.get("@context", "")).lower()
        if req_ctx not in ctx:
            errors.append(f"Block #{idx}: missing or invalid @context (expected '{req_ctx}')")

        if "@graph" in parsed:
            if not isinstance(parsed["@graph"], list) or not parsed["@graph"]:
                errors.append(f"Block #{idx}: @graph must be a non-empty array")
            nodes = parsed["@graph"] if isinstance(parsed["@graph"], list) else []
        else:
            nodes = [parsed]

        has_type = any(isinstance(n, dict) and "@type" in n for n in nodes)
        if not has_type:
            errors.append(f"Block #{idx}: missing @type in root or @graph nodes")

        nodes_checked = 0
        for n in nodes:
            nodes_checked += validate_node(n, rules, idx, errors)

        summaries.append({"block": idx, "nodes_checked": nodes_checked})

    return summaries, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate JSON-LD blocks in HTML/Markdown files against Schema.org rules."
    )
    parser.add_argument("input_path", help="Path to Markdown, HTML, or JSON-LD file")
    parser.add_argument(
        "--rules",
        default=str(Path(__file__).resolve().parent.parent / "assets" / "schema-org-rules.json"),
        help="Path to schema-org-rules.json",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    in_path = Path(args.input_path)
    if not in_path.is_file():
        print(f"Error: input file not found: {in_path}", file=sys.stderr)
        return 2

    try:
        text = in_path.read_text(encoding="utf-8", errors="strict")
    except OSError as exc:
        print(f"Error: could not read {in_path}: {exc}", file=sys.stderr)
        return 2

    if not text.strip():
        print(f"Error: input file is empty: {in_path}", file=sys.stderr)
        return 2

    rules_path = Path(args.rules)
    if not rules_path.is_file():
        print(f"Error: rules JSON not found: {rules_path}", file=sys.stderr)
        return 2
    try:
        rules = json.loads(rules_path.read_text(encoding="utf-8", errors="strict"))
        if not isinstance(rules, dict) or "types" not in rules:
            raise ValueError("Rules JSON must contain 'types' object")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: malformed rules JSON: {exc}", file=sys.stderr)
        return 2

    summaries, errors = validate_document(text, rules)
    passed = len(errors) == 0
    payload = {
        "file": str(in_path),
        "blocks_found": len(summaries),
        "valid": passed,
        "errors": errors,
        "blocks": summaries,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"JSON-LD Validator ({in_path.name} | blocks={len(summaries)} | valid={passed})")
        for err in errors:
            print(f"  FAIL: {err}", file=sys.stderr)

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
