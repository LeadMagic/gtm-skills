#!/usr/bin/env python3
"""Remove AI coding agent/tool trailers from a git commit message file.

Human ``Co-authored-by:`` lines are preserved; only bot/agent identities,
agent ``Made with [...]`` / ``Generated with [...]`` footers, and bot
``Signed-off-by:`` trailers are stripped.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

AGENT_NAMES = (
    "cursor",
    "claude(?: code)?",
    "anthropic",
    "codex",
    "openai",
    "(?:github[- ]?)?copilot",
    "gemini(?: cli)?",
    "google",
    "windsurf",
    "codeium",
    "devin",
    "cognition",
    "grok",
    "xai",
    "aider",
    "openhands",
    "openclaw",
    "cline",
    "roo(?: code)?",
    "goose",
    "amp",
    "warp",
    "bot",
    "github-actions\\[bot\\]",
)

_AGENT_NAME_PATTERN = "(?:" + "|".join(AGENT_NAMES) + ")"
_AGENT_DOMAIN_PATTERN = r"(?:noreply@anthropic\.com|[a-z0-9._-]*(?:bot|agent|anthropic|openai|cursor|copilot)[a-z0-9._-]*@)"


def is_blocked_trailer(line: str) -> bool:
    stripped = line.strip()
    if re.match(r"^(?:made|generated)\s+with\s+(?:\[)?", stripped, re.I) and re.search(
        _AGENT_NAME_PATTERN + r"|cursor|claude|copilot|codex|gemini|grok", stripped, re.I
    ):
        return True
    coauthor = re.match(r"^co-authored-by:\s*(.+)$", stripped, re.I)
    if coauthor:
        value = coauthor.group(1).lower()
        if "noreply@anthropic.com" in value:
            return True
        return bool(
            re.search(rf"\b{_AGENT_NAME_PATTERN}\b", value)
            or re.search(rf"<{_AGENT_DOMAIN_PATTERN}[^>]*>", value)
            or re.search(r"\[bot\]|bot@|agents?@", value)
        )
    signed = re.match(r"^signed-off-by:\s*(.+)$", stripped, re.I)
    if signed:
        value = signed.group(1).lower()
        return bool(
            re.search(r"\[bot\]|bot@|\bbot\b|\bagent\b", value)
            or re.search(rf"\b{_AGENT_NAME_PATTERN}\b", value)
            or "noreply@anthropic.com" in value
        )
    return False


def strip_message(text: str) -> str:
    lines = text.splitlines()
    kept = [line for line in lines if not is_blocked_trailer(line)]
    while kept and not kept[-1].strip():
        kept.pop()
    return "\n".join(kept).rstrip() + ("\n" if kept else "")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: strip-commit-trailers.py <commit-msg-file>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    original = path.read_text(encoding="utf-8", errors="replace")
    cleaned = strip_message(original)
    if cleaned != original:
        path.write_text(cleaned, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
