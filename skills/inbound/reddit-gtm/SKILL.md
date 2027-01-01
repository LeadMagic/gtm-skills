---
name: reddit-gtm
description: >-
  Use when designing an ethical, durable B2B Reddit go-to-market motion, vetting
  subreddits, or turning practitioner threads into high-trust pipeline and LLM
  citations. Explicitly prohibits deceptive multi-account personas, undisclosed
  promotional seeding, vote manipulation, and ban evasion. Triggers on:
  "Reddit GTM", "subreddit marketing", "Reddit organic", "Reddit community",
  "Reddit LLM citations".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: inbound
  tags: [reddit-gtm, community-inbound, llm-citations, practitioner-led, attribution]
  related_skills: [community-led-growth, ai-visibility-audit, citation-harvesting, earned-media-pr]
  frameworks:
    - "Reddit Inc. — Moderator Code of Conduct & Self-Promotion 9:1 Rule"
    - "Gartner / Forrester — Dark Social & Self-Reported Attribution"
    - "SparkToro / Amanda Natividad — Zero-Click Content & Practitioner Trust"
---

# Reddit GTM

## Overview

Reddit is one of the highest-leverage organic channels in B2B because practitioners ask unfiltered buying questions there—and answer engines (ChatGPT, Perplexity, Google AI Overviews) heavily cite Reddit threads in commercial comparisons. Yet most B2B teams burn the channel within weeks by treating subreddits like ad inventory or running covert "growth hacks" that trigger permanent domain bans and public backlash.

This skill builds a durable, transparent Reddit GTM program: vetting subreddits by ICP density and moderator friction, establishing disclosed founder/practitioner identity, delivering value-first answers that earn both thread trust and LLM citation visibility, triaging brand mentions, and measuring impact via self-reported attribution.

**Non-negotiable ethics guardrail:** Never use deceptive multi-account personas, burner accounts, undisclosed employee shills, coordinated upvoting/vote manipulation, or ban evasion. Every company-affiliated post or comment must disclose affiliation transparently when mentioning or recommending your own product.

## When to Use

- User asks to "build a Reddit GTM strategy", "vet subreddits for B2B", or "get customers from Reddit without getting banned"
- User wants to capture high-intent "best tool for X" threads that also feed AI answer-engine citations
- User needs a brand-mention triage and de-escalation workflow for Reddit criticism
- User wants to attribute Reddit-sourced pipeline without brittle last-click UTM links

Do NOT use for:
- Building an owned Slack/Circle/Discord peer community — use `community-led-growth`
- Auditing overall brand visibility across AI answer engines — use `ai-visibility-audit`
- Systematic third-party citation outreach — use `citation-harvesting`

## Authoritative Foundations

- **Reddit Moderator Code of Conduct & Self-Promotion Guidelines.** Subreddits are volunteer-moderated communities with strict rules on self-promotion (commonly the 9:1 value-to-self-reference ratio) and zero tolerance for manipulation, undisclosed promotional seeding, or ban evasion.
- **Zero-Click Practitioner Content (Amanda Natividad / SparkToro).** Native, complete answers inside the thread outperform link-drops. Readers click through to profiles or search the brand only after the comment solves their immediate problem.
- **Dark Social & Self-Reported Attribution (Chris Walker / Refine Labs).** Most Reddit buyers never click a tracked link in-thread; they read, lurk, search the brand directly, and report "Reddit" in the "How did you hear about us?" form field.

## Step-by-Step Process

### Phase 1: Vet Subreddits for ICP Density & Mod Friction

Score candidate subreddits across four dimensions using `scripts/subreddit-fit-scorer.py`:
1. **ICP Density (1–5):** Do target buyers actively ask workflow/tool questions here?
2. **Weekly Active Problem Threads (count):** Are there enough relevant threads per week to justify monitoring?
3. **Moderator Self-Promo Friction (1–5, where 5 = hostile/zero-links):** Read the sidebar rules, pinned megathreads, and recent removals before posting.
4. **LLM Citation Visibility (1–5):** Do threads from this subreddit surface in Google SERPs and AI answer citations for category queries?

Classify each subreddit as **Go**, **Caution**, or **Skip**.

### Phase 2: Establish Transparent Identity & Contribution Rules

- Use real personal accounts (`u/firstname_company` or personal handle with clear bio/flair) — **never** deceptive alternate personas, burner accounts, or undisclosed shills.
- Follow the **9:1 value ratio**: at least 9 purely helpful, product-agnostic answers or teardown comments for every 1 mention of your product.
- When your product is genuinely relevant, lead with the exact limitation or alternative first, disclose your role ("Full disclosure: I work on X"), and include at least two non-affiliated alternatives.

### Phase 3: Value-First Answer Formats & LLM Citation Leverage

Structure high-trust comments using the **Context -> Diagnosis -> Tradeoffs -> Concrete Steps** format:
- Answer the full question inside Reddit without gating behind a link.
- Use specific numbers, configs, or SQL/workflow snippets that practitioners can copy immediately.
- Cross-link `ai-visibility-audit` and `citation-harvesting` to track which Reddit comparison threads appear in AI search responses for your category keywords.

### Phase 4: Brand-Mention Triage & De-Escalation

Classify inbound brand mentions into 4 severity tiers:
- **P1 (Outage / Security / Billing):** Acknowledge publicly within 2 hours, take resolution to official support ticket, post a concise resolution summary back to the thread.
- **P2 (Product Gap / Pricing Friction):** Thank the poster transparently, confirm whether it is on the roadmap or a known limitation, never argue.
- **P3 (Comparison / Evaluation):** Provide factual comparison criteria and disclose affiliation.
- **P4 (Competitor Mention / Praise):** Upvote genuinely helpful community answers; never engage in undisclosed promotional seeding.

### Phase 5: Self-Reported Attribution & Pipeline Tracking

- Add an open-text or dropdown `"How did you hear about us?"` field on demo/signup forms capturing `Reddit` and specific thread/topic recall.
- Pair self-reported attribution with branded search lift and direct/organic landing-page cohorts rather than relying solely on UTM clicks (many subreddits ban link shorteners and UTM-tagged URLs).

## Output Format

Deliver a structured markdown blueprint matching `templates/output-template.md`:
1. Subreddit Vetting Matrix (`Go / Caution / Skip` scores)
2. Identity, Disclosure & Anti-Manipulation Policy
3. Value-First Contribution Playbook & 9:1 Cadence
4. LLM Citation & Thread Capture Plan
5. Brand-Mention Triage & De-Escalation SLA
6. Self-Reported Attribution & Measurement Plan
7. Quality Check

## Quality Check

- [ ] At least 4 subreddits vetted with numeric scores and `Go / Caution / Skip` tiering
- [ ] Explicit prohibition of deceptive multi-account personas, burner accounts, undisclosed promotional seeding, and vote manipulation
- [ ] Mandatory affiliation disclosure rule documented for all product mentions
- [ ] Value-first comment structure and 9:1 contribution ratio defined
- [ ] Brand-mention triage SLA covers P1–P4 severity tiers
- [ ] Self-reported attribution ("How did you hear about us?") included alongside branded search / direct lift

## Common Pitfalls

1. **Using burner accounts or "friendly" upvotes to seed threads.** Reddit's anti-evil operations and subreddit mods detect device/IP/pattern clustering quickly, resulting in sitewide domain blacklists. *Fix:* Enforce strict transparent identity and zero vote manipulation.
2. **Dropping UTM links in every comment.** Mods treat UTM-heavy comments as spam. *Fix:* Deliver zero-click answers and measure via self-reported attribution.
3. **Treating every subreddit identically.** `r/sysadmin` has very different norms from `r/SaaS`. *Fix:* Score mod friction per subreddit before engaging.

## Execution Artifacts

- `references/framework-notes.md` — Subreddit scoring rubrics, 9:1 disclosure rules, LLM citation mechanics, and dark-social attribution thresholds
- `templates/output-template.md` — Complete Reddit GTM blueprint template
- `scripts/check-output.py` — Tier-2 deliverable validator (rejects deceptive promotional seeding and hollow plans)
- `assets/subreddit-vetting-matrix.csv` — Sample subreddit vetting input dataset
- `assets/reddit-contribution-rules.json` — Machine-readable disclosure and compliance guardrails
- `scripts/subreddit-fit-scorer.py` — Deterministic CLI scorer classifying subreddits into `Go / Caution / Skip`
- `scripts/fixtures/fail-deceptive-seeding.md` — Supporting execution artifact
- `scripts/fixtures/fail-hollow-skeleton.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-attribution-or-vetting.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-sections.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **community-led-growth**: Building owned Slack/Circle/Discord peer communities
- **ai-visibility-audit**: Measuring how LLM answer engines cite your brand and Reddit threads
- **citation-harvesting**: Broader third-party citation and comparison-thread capture
- **earned-media-pr**: Coordinating PR and third-party credibility alongside community presence
