---
name: ai-visibility-audit
description: >-
  Use when auditing brand visibility, citations, and Share-of-Model across
  ChatGPT, Perplexity, Google AI Overviews, Gemini, and Claude. Produces a
  buyer prompt panel, citation vs. recommendation gap table, AI crawler and
  llms.txt readiness audit, and hallucination source-correction map.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: content-seo
  tags: [ai-seo, geo, aeo, share-of-model, citations, llms-txt]
  related_skills: [aeo-strategy, citation-harvesting, technical-seo-audit, schema-markup]
  frameworks:
    - "Rand Fishkin & Amanda Natividad (SparkToro) — AI Visibility & Brand Mention Research"
    - "Kevin Indig (Growth Memo) — AI Search Citation & Traffic Studies"
    - "Michael King (iPullRank) — Query Fan-Out & Relevance Engineering"
    - "Google Search Central — AI Features and Your Website"
---

# AI Visibility Audit

## Overview

Teams often track traditional blue-link rankings while losing category consideration inside AI answer engines. Worse, one-off prompt checks create false confidence because LLM outputs vary by phrasing, query fan-out, and retrieval source.

This skill establishes a repeatable AI SEO / GEO diagnostic across ChatGPT, Perplexity, Google AI Overviews/AI Mode, Gemini, and Claude. It separates brand recommendation frequency from clickable citation share, audits AI crawler and `llms.txt` access, and maps factual hallucinations back to the third-party sources that caused them.

## When to Use

- User asks to "audit our AI visibility", "measure Share-of-Model", or "check why ChatGPT recommends competitors"
- User needs a repeatable GEO / AI search baseline before investing in content or digital PR
- User suspects AI engines are hallucinating pricing, integrations, or positioning
- User wants to verify `robots.txt` AI bot rules and `llms.txt` readiness

Do NOT use for:
- Building a full answer-engine content roadmap from scratch — use `aeo-strategy`
- Executing third-party link and mention outreach campaigns — use `citation-harvesting`
- Diagnosing Core Web Vitals, crawl depth, or status codes — use `technical-seo-audit`

## Authoritative Foundations

- **Rand Fishkin & Amanda Natividad (SparkToro) — AI Visibility & Brand Mention Research.** Demonstrates that AI engines reward consistent third-party brand mentions and co-occurrence across the web more than isolated on-site keyword density, and that prompt-panel variance requires multi-prompt sampling.
- **Kevin Indig (Growth Memo) — AI Search Citation & Traffic Studies.** Separates brand mention/recommendation rate from cited-URL click share across Google AI Overviews, ChatGPT, and Perplexity to quantify zero-click vs. referral impact.
- **Michael King (iPullRank) — Query Fan-Out & Relevance Engineering.** Explains how AI search decomposes a single buyer prompt into multiple sub-queries (fan-out) and retrieves passages from comparison, documentation, and review pages.
- **Google Search Central — AI Features and Your Website.** Defines technical eligibility for AI Overviews and AI Mode: crawlable indexable pages, structured data alignment, and `nosnippet`/`data-nosnippet` controls.

## Step-by-Step Process

### Phase 1: Construct the Buyer Prompt Panel (20–50 Prompts)

1. Group prompts by buyer stage:
   - **Category Discovery:** "best [category] software for [ICP]", "tools to solve [pain]"
   - **Comparison & Alternatives:** "[Brand] vs [Competitor]", "[Competitor] alternatives for [use case]"
   - **Pricing & Implementation:** "[Brand] pricing", "does [Brand] integrate with [stack]"
2. Test every prompt across at least 3–5 engines (ChatGPT, Perplexity, Google AI Overviews, Gemini, Claude) using clean, unpersonalized sessions.
3. Log whether the brand is **Recommended** (named in prose), **Cited** (linked as a source), and its **Position / Sentiment**.

### Phase 2: Compute Share-of-Model & Citation Gap

1. Calculate **Recommendation Share** (`prompts mentioning brand / total prompts`) and **Citation Share** (`brand URL citations / total citations`) against top 3–4 competitors.
2. Flag **Citation-without-Recommendation** (cited as data source, omitted from shortlist) and **Recommendation-without-Citation** (named in prose, but competitor or G2/Reddit gets the link).
3. Identify fan-out sub-topics (security, pricing, integrations, migration) where competitors own the retrieved passages.

### Phase 3: Audit AI Crawler & `llms.txt` Readiness

1. Inspect `robots.txt` for `OAI-SearchBot`, `GPTBot`, `PerplexityBot`, `ClaudeBot`, `Google-Extended`, and `CCBot`.
2. Distinguish **search/retrieval bots** (`OAI-SearchBot`, `PerplexityBot`, `Googlebot`) from **model-training bots** (`GPTBot`, `Google-Extended`, `CCBot`) so legal/security policies do not accidentally block live AI search citations.
3. Audit `/llms.txt` (and `/llms-full.txt` if present) for clean Markdown links to docs, pricing, security, and integration pages, plus SSR/HTML readability without JS-only rendering blocks.

### Phase 4: Build the Hallucination & Source-Correction Map

1. Log every inaccurate claim (stale pricing, discontinued tier, wrong integration, confused brand entity).
2. Trace each hallucination to the retrieved source URL (e.g., outdated G2 profile, old press release, unmaintained docs subdomain, Wikipedia/Wikidata entry).
3. Assign a concrete owner, target URL, and remediation action ranked by revenue impact.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Executive Baseline & Share-of-Model
2. Buyer Prompt Panel (>=10 prompts logged across >=3 AI engines)
3. Citation vs. Recommendation Gap
4. AI Crawler & `llms.txt` Readiness
5. Hallucination & Source-Correction Map
6. Quality Check

## Quality Check

- [ ] Prompt panel includes at least 10 buyer prompts tested across at least 3 AI engines
- [ ] Share-of-Model metrics separate Recommendation Share from Citation Share
- [ ] AI crawler table distinguishes search/retrieval bots from training bots and checks `llms.txt`
- [ ] Every logged hallucination maps to a specific retrieved source URL and remediation owner
- [ ] Zero fabricated metrics; simulated or sample rows are labeled clearly if no live run was provided

## Common Pitfalls

1. **Blocking retrieval bots while trying to block training.** Disallowing `OAI-SearchBot` or `PerplexityBot` removes live citations. *Fix:* Separate `GPTBot`/`CCBot` training rules from live search bots.
2. **Testing only branded prompts.** Asking "What is [Brand]?" hides category invisibility. *Fix:* Weight >=70% of the prompt panel toward unbranded discovery and comparison queries.
3. **Treating one prompt run as ground truth.** LLM answers are non-deterministic. *Fix:* Run a fixed 20–50 prompt panel on a monthly cadence and track directional Share-of-Model trends.

## Execution Artifacts

- `references/framework-notes.md` — Operational notes on SparkToro, Kevin Indig, iPullRank Query Fan-Out, and Google AI Search Central guidance
- `templates/output-template.md` — Structured AI visibility audit template with `[placeholder]` tokens
- `scripts/check-output.py` — Validator enforcing prompt panel size, multi-engine coverage, Share-of-Model metrics, crawler table, and source-correction actions

## Related Skills

- **aeo-strategy**: Strategic answer-engine content roadmap informed by audit gaps
- **citation-harvesting**: Third-party mention and listicle outreach to close recommendation gaps
- **technical-seo-audit**: Sitewide crawlability, rendering, and indexation diagnostics
- **schema-markup**: Entity `@id` graph and JSON-LD structured data for machine readability
