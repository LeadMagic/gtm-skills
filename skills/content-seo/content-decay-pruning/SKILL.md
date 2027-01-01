---
name: content-decay-pruning
description: >-
  Use when diagnosing organic traffic decay, keyword cannibalization, or thin
  content from GSC and GA4 exports. Produces a page-level Refresh vs.
  Consolidate (301) vs. Prune (410/noindex) decision matrix, redirect map, and
  30/60/90-day recovery plan.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: content-seo
  tags: [content-decay, content-pruning, cannibalization, 301-redirects, gsc, seo]
  related_skills: [seo-strategy, technical-seo-audit, pillar-pages, pseo-indexation-scaling]
  frameworks:
    - "Kevin Indig (Growth Memo) — Content Decay & Pruning Frameworks"
    - "Aleyda Solis — SEO Content Consolidation & Pruning"
    - "Eli Schwartz — Product-Led SEO"
    - "Google Search Central — Creating Helpful, People-First Content"
---

# Content Decay & Pruning

## Overview

Publishing new articles while ignoring decaying and overlapping URLs dilutes crawl budget, splits internal link equity, and triggers keyword cannibalization. On the other hand, blindly deleting old posts breaks external backlinks and erases long-tail conversions.

This skill turns Google Search Console (GSC) and GA4 exports into a deterministic URL-by-URL disposition plan: `Refresh`, `Consolidate-301`, `Prune-410`, or `Noindex`, complete with a 301 redirect map and 30/60/90-day recovery checkpoints.

## When to Use

- User asks to "audit content decay", "fix keyword cannibalization", or "prune thin blog posts"
- Organic clicks or impressions dropped YoY across older editorial or landing pages
- Multiple URLs rank on pages 2–3 for the same commercial or informational query
- User is preparing a site migration or content cleanup before scaling new SEO pages

Do NOT use for:
- Designing a net-new editorial roadmap — use `seo-strategy`
- Auditing sitewide rendering, CWV, or server log errors — use `technical-seo-audit`
- Governing 10,000+ programmatic pages and sitemaps — use `pseo-indexation-scaling`

## Authoritative Foundations

- **Kevin Indig (Growth Memo) — Content Decay & Pruning Frameworks.** Defines decay thresholds using YoY click/impression deltas, backlink retention checks, and traffic-value triage before deciding between refresh and removal.
- **Aleyda Solis — SEO Content Consolidation & Pruning.** Provides decision trees separating zero-traffic/zero-link pages (`410`/`noindex`) from overlapping intent pages that require `301` consolidation into a stronger canonical hub.
- **Eli Schwartz — Product-Led SEO.** Grounds pruning decisions in business/conversion intent rather than vanity pageviews, ensuring pages serving high-intent buyers are refreshed rather than cut.
- **Google Search Central — Creating Helpful, People-First Content.** Establishes quality criteria for thin, outdated, or redundant pages that drag down sitewide helpfulness signals.

## Step-by-Step Process

### Phase 1: Pull & Normalize GSC + GA4 Baseline

1. Export 16-month GSC page/query data (comparing last 90 days vs. prior year same 90 days) alongside GA4 conversions/assisted pipeline and referring domains.
2. Flag **Decaying URLs** (clicks down >=25% YoY or average position slipped >=3 spots with stable impressions).
3. Flag **Cannibalizing Clusters** (2+ URLs each receiving >=10% of impressions for the same primary query).

### Phase 2: Assign Explicit Disposition Codes

Apply one action code per audited URL:
- **`Refresh`**: High commercial/product-led intent or referring domains, but stale examples, weak depth, or slipped CTR.
- **`Consolidate-301`**: Overlapping intent with a stronger primary URL; merge unique sections/proof into the survivor and `301` redirect the retired URL.
- **`Prune-410`**: Zero organic clicks over 12 months, zero referring domains, zero conversions, and no internal utility; return `410 Gone` and remove internal links.
- **`Noindex`**: Needed for users/sales enablement (e.g., old event recaps, gated PDFs, thin tag archives) but should not compete in Google's index.

### Phase 3: Build the 301 Redirect & Internal-Link Cleanup Map

1. Map every `Consolidate-301` source URL to its exact destination URL (never bulk-redirect to the homepage, which Google treats as a soft 404).
2. Schedule internal-link updates so no live navigation or body links point to `301` or `410` URLs, and remove pruned/noindexed URLs from XML sitemaps.

### Phase 4: Set 30/60/90-Day Recovery Checkpoints

Define concrete KPI gates for refreshed and consolidated clusters (indexation confirmation at Day 30, impression/position stabilization at Day 60, click & conversion recovery at Day 90).

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Decay & Cannibalization Summary
2. GSC & GA4 Content Audit Table
3. 301 Redirect & Consolidation Map
4. Refresh Briefs & Thin-Content Remediation
5. 30/60/90-Day Recovery Checkpoints
6. Quality Check

## Quality Check

- [ ] Every audited URL includes GSC clicks/impressions delta and referring-domain or conversion context
- [ ] Every URL is assigned an explicit action code (`Refresh`, `Consolidate-301`, `Prune-410`, or `Noindex`)
- [ ] 301 redirect map routes retired URLs to topically matching destination URLs (never blanket homepage redirects)
- [ ] Internal-link and XML sitemap cleanup steps are included
- [ ] 30/60/90-day recovery checkpoints include measurable targets

## Common Pitfalls

1. **Redirecting pruned pages to the homepage.** Google treats irrelevant homepage redirects as soft 404s. *Fix:* Return `410` for true deadwood with zero links, or `301` only to a direct topical equivalent.
2. **Deleting pages with valuable backlinks or sales-assisted conversions.** *Fix:* Always check referring domains and GA4/CRM conversions before assigning `Prune-410`.
3. **Leaving redirected URLs in internal links and sitemaps.** *Fix:* Update all internal anchors and regenerate XML sitemaps in the same release.

## Execution Artifacts

- `references/framework-notes.md` — Decision thresholds from Kevin Indig, Aleyda Solis, Eli Schwartz, and Google Search Central
- `templates/output-template.md` — Structured decay audit, redirect map, and 30/60/90-day checkpoint template
- `scripts/check-output.py` — Validator enforcing GSC metrics, action codes, 301 redirect map, and recovery checkpoints

## Related Skills

- **seo-strategy**: Net-new topic cluster and editorial prioritization
- **technical-seo-audit**: Sitewide crawl, indexation, and redirect-chain diagnostics
- **pillar-pages**: Consolidating fragmented posts into authoritative hub pages
- **pseo-indexation-scaling**: Indexation governance and kill-switches for programmatic pages
