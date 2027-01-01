---
name: comparison-pages
description: >-
  Use when creating high-intent bottom-of-funnel SEO comparison pages ("Us vs.
  Competitor" and "Best Competitor Alternatives"). Produces a SERP research
  brief, honest comparison matrix with "Choose Competitor When" criteria,
  migration proof block, and FTC substantiation checklist.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-marketing
  tags: [comparison-pages, bofu, seo, competitive-marketing, alternatives, product-marketing]
  related_skills: [battlecard-builder, competitive-intel, positioning-messaging, seo-strategy, landing-page-copy]
  frameworks:
    - "Jimmy Daly / Superpath — Bottom-of-Funnel Comparison Content Strategy"
    - "Ryan Law / Ahrefs — Commercial-Intent BOFU Content Playbook"
    - "FTC Act Section 5 & Endorsement Guides — Truthful Comparative Claims & Substantiation"
---

# Comparison Pages ("Us vs. Competitor" & Alternatives)

## Overview

Most B2B "Us vs. Competitor" pages read like defensive propaganda: every row has a green checkmark for the vendor and a red X for the competitor, pricing is omitted or outdated, and unverified claims invite both buyer skepticism and legal takedown letters.

This skill produces a high-converting, legally sound bottom-of-funnel (BOFU) comparison page specification: a SERP and competitor-pricing research brief, an honest feature/use-case comparison matrix that explicitly names who the competitor *is* better for, a switching/migration proof block, structured-data and internal-linking wiring, and an FTC Act Section 5 truthful comparative claims checklist.

## When to Use

- Launching "Us vs. [Competitor]" or "Best [Competitor] Alternatives" BOFU SEO pages
- Refreshing stale comparison pages with current pricing, G2/customer proof, and migration steps
- Auditing comparative marketing claims for honesty, buyer trust, and FTC substantiation hygiene

Do NOT use for:
- Internal-only sales rep competitive battlecards and talk tracks — use `battlecard-builder`
- Raw competitive win/loss intelligence gathering — use `competitive-intel` or `win-loss-analysis`

## Authoritative Foundations

- **Jimmy Daly / Superpath — Bottom-of-Funnel Comparison Content Strategy.** Builds buyer credibility by acknowledging competitor strengths upfront, framing trade-offs around ICP fit rather than blanket superiority, and pairing claims with real customer switch stories.
- **Ryan Law / Ahrefs — Commercial-Intent BOFU Content Playbook.** Targets high-intent `[Competitor] vs [Us]` and `[Competitor] alternatives` SERPs with scannable verdict summaries, transparent pricing tables, and structured internal links from product and integration pages.
- **FTC Act Section 5 & Endorsement Guides — Truthful Comparative Advertising.** Requires that objective comparative claims (pricing, speed, feature availability) be truthful, non-misleading, substantiated by dated public documentation, and accompanied by clear disclosure of any incentivized reviews or affiliate relationships.

## Step-by-Step Process

### Phase 1: SERP & Competitor Pricing Research Brief
1. **Target Queries & SERP Intent:** Capture exact primary keyword (`[Us] vs [Competitor]` or `[Competitor] alternatives`), monthly volume, current SERP winners (G2, Reddit, competitor pages), and buyer evaluation criteria.
2. **Dated Pricing & Docs Snapshot:** Record both vendors' public pricing tiers, seat minimums, and feature gates with an explicit `Verified Date (YYYY-MM-DD)` and source URL.

### Phase 2: Honest Comparison Matrix & "Choose Competitor When"
1. **Above-the-Fold Verdict:** 2-sentence TL;DR summarizing the core architectural/ICP difference.
2. **Feature & Use-Case Matrix:** Compare 6–8 buyer-critical dimensions using concrete values (`Included on Pro`, `$15/seat`, `API-only`) rather than vague checkmarks.
3. **"Choose [Competitor] When..." vs. "Choose [Us] When...":** Explicitly name 2–3 scenarios where the competitor IS the better choice (e.g., *on-prem deployment*, *<5-person hobby team*, *legacy SAP ERP native connector*).

### Phase 3: Switching & Migration Proof Block
Include a concrete 3-step migration path (`Export → Import/Crosswalk → Cutover`), expected migration timeline (e.g., `<48 hours`), and a real/attributed customer switch quote or case-study metric.

### Phase 4: Schema, Internal Linking & FTC Substantiation Checklist
Specify `FAQPage` / `Product` JSON-LD, internal links from `/pricing`, `/features`, and blog hubs, and complete the FTC substantiation checklist (no unverified superlatives, dated competitor pricing, clear review/G2 attribution).

> **Compliance Note:** This checklist supports marketing substantiation hygiene and is not legal advice; have legal counsel review high-risk comparative claims before publishing.

## Output Format

Deliver a complete page specification matching `templates/output-template.md`:
1. SERP & Competitor Pricing Research Brief
2. Above-the-Fold Verdict & Honest Comparison Matrix
3. "Choose Competitor When" vs. "Choose Us When"
4. Switching & Migration Proof Block
5. SEO Wiring & FTC Substantiation Checklist
6. Quality Check

## Quality Check

- [ ] SERP brief records target keywords, search intent, and dated competitor pricing sources
- [ ] Comparison matrix uses concrete values (not all green checks vs. red Xs)
- [ ] Explicit "Choose Competitor When" section names >=2 scenarios where competitor fits better
- [ ] Migration/switching proof block includes timeline and concrete switching steps
- [ ] FTC substantiation checklist verifies dated pricing, public source links, and disclosure hygiene

## Common Pitfalls

1. **100% green checkmarks for Us, 100% red Xs for Competitor.** Buyers immediately distrust biased tables and bounce back to Reddit/G2. *Fix:* Explicitly state where the competitor wins.
2. **Publishing outdated competitor pricing without a verification date.** Stale pricing undermines trust and creates deceptive-advertising risk. *Fix:* Stamp `Pricing verified as of YYYY-MM-DD` with public URLs.
3. **Making unsubstantiated claims ("10x faster," "never fails").** Violates FTC Section 5 substantiation standards. *Fix:* Replace superlatives with dated benchmarks or scoped customer metrics.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Superpath BOFU strategy, Ahrefs commercial-intent playbook, and FTC comparative advertising hygiene
- `templates/output-template.md` — Comparison page brief and copy specification template
- `scripts/check-output.py` — Executable validator enforcing SERP/pricing brief, honest matrix with "Choose Competitor When", migration proof, and FTC substantiation checklist

## Related Skills

- **battlecard-builder**: Internal sales-rep competitive battlecards and objection handling
- **competitive-intel**: Ongoing competitor monitoring and feature/pricing tracking
- **positioning-messaging**: Core differentiation and value proposition messaging
- **seo-strategy**: Broader organic search roadmap and internal-linking architecture
- **landing-page-copy**: Conversion copywriting for commercial landing pages
