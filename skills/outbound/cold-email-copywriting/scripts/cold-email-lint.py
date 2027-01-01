#!/usr/bin/env python3
"""Offline cold email copy linter with RULE (exit 1) and CHECK (warn) tiers."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SPAM_LEXICON = (
    "act now",
    "buy now",
    "click here",
    "free money",
    "guaranteed",
    "100% free",
    "limited time",
    "risk-free",
    "urgent",
    "winner",
    "no obligation",
    "double your",
)

AI_SLOP_OPENERS = (
    "hope this email finds you well",
    "i hope this finds you well",
    "i hope you're doing well",
    "i hope you are doing well",
    "just checking in",
    "touching base",
    "circling back",
    "per my last email",
)

MERGE_TOKEN_RE = re.compile(r"(\{\{[^}]+\}\}|\[(?:Name|First\s*name|Last\s*name|Company|Industry|Role|Title|Email\s*body|subject\s*line)\])", re.I)
LINK_RE = re.compile(r"https?://\S+", re.I)
TOUCH_SPLIT_RE = re.compile(r"^###\s+Touch\s+\d+.*$", re.M | re.I)


def count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]{1,2}", w)
    return max(1, len(groups))


def flesch_kincaid_grade(text: str) -> float:
    sentences = [s for s in re.split(r"[.!?]+", text) if re.search(r"[a-zA-Z]", s)]
    words = re.findall(r"[a-zA-Z']+", text)
    if not sentences or not words:
        return 0.0
    syllables = sum(count_syllables(w) for w in words)
    grade = 0.39 * (len(words) / len(sentences)) + 11.8 * (syllables / len(words)) - 15.59
    return round(max(0.0, grade), 2)


def jaccard_similarity(a: str, b: str) -> float:
    sa = set(re.findall(r"[a-z0-9]{2,}", a.lower()))
    sb = set(re.findall(r"[a-z0-9]{2,}", b.lower()))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def extract_touches(text: str) -> list[str]:
    matches = list(TOUCH_SPLIT_RE.finditer(text))
    if not matches:
        return [text.strip()]
    touches = []
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        # Stop before next ## section
        next_h2 = re.search(r"^##\s+", body, re.M)
        if next_h2:
            body = body[:next_h2.start()].strip()
        if body:
            touches.append(body)
    return touches


def lint_text(text: str) -> dict:
    rules_failed: list[str] = []
    checks_warned: list[str] = []

    touches = extract_touches(text)
    first_touch = touches[0] if touches else text
    first_words = len(re.findall(r"\S+", first_touch))

    if first_words > 150:
        rules_failed.append(f"RULE: Touch 1 word count {first_words} exceeds 150-word hard limit.")
    elif first_words > 90:
        checks_warned.append(f"CHECK: Touch 1 word count {first_words} exceeds 90-word target.")

    fk_grade = flesch_kincaid_grade(first_touch)
    if fk_grade > 9.5:
        rules_failed.append(f"RULE: Flesch-Kincaid grade {fk_grade} exceeds 9.5 ceiling.")

    lower = text.lower()
    for term in SPAM_LEXICON:
        if term in lower:
            rules_failed.append(f"RULE: Spam-trigger phrase found: '{term}'.")

    for opener in AI_SLOP_OPENERS:
        if opener in lower:
            rules_failed.append(f"RULE: AI-slop opener/filler found: '{opener}'.")

    links = LINK_RE.findall(first_touch)
    if len(links) > 2:
        rules_failed.append(f"RULE: Too many links in Touch 1 ({len(links)} > 2).")

    tokens = MERGE_TOKEN_RE.findall(text)
    if tokens:
        rules_failed.append(f"RULE: Unresolved merge tokens found: {', '.join(sorted(set(tokens)))}.")

    max_jaccard = 0.0
    for i in range(len(touches)):
        for j in range(i + 1, len(touches)):
            sim = jaccard_similarity(touches[i], touches[j])
            max_jaccard = max(max_jaccard, sim)
            if sim > 0.75:
                rules_failed.append(
                    f"RULE: Touch {i + 1} and Touch {j + 1} Jaccard similarity {sim:.2f} > 0.75 (copy-paste follow-up)."
                )

    return {
        "passed": len(rules_failed) == 0,
        "touch_count": len(touches),
        "touch1_word_count": first_words,
        "flesch_kincaid_grade": fk_grade,
        "max_jaccard_similarity": round(max_jaccard, 3),
        "rules_failed": rules_failed,
        "checks_warned": checks_warned,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint cold email copy for word count, readability, spam, slop, and Jaccard similarity.")
    parser.add_argument("path", help="Path to markdown or text file containing cold email copy")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    p = Path(args.path)
    if not p.is_file():
        print(f"Error: file not found: {p}", file=sys.stderr)
        return 2

    text = p.read_text(encoding="utf-8", errors="replace")
    if not text.strip():
        print(f"Error: file is empty: {p}", file=sys.stderr)
        return 2

    res = lint_text(text)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        status = "PASS" if res["passed"] else "FAIL"
        print(f"{status}: touches={res['touch_count']}, touch1_words={res['touch1_word_count']}, FK_grade={res['flesch_kincaid_grade']}, max_jaccard={res['max_jaccard_similarity']}")
        for w in res["checks_warned"]:
            print(f"  WARN: {w}")
        for f in res["rules_failed"]:
            print(f"  FAIL: {f}")

    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
