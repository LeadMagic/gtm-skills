---
name: google-ads-playbook
description: >-
  B2B Google Ads operating playbook covering intent-tiered Search campaigns,
  Performance Max with brand exclusions, Quality Score diagnostics, gclid
  offline SQL/Opportunity conversion sync, PPC unit-economics forecasting, and
  write-safety guardrails. Use when launching, auditing, or scaling Google Ads
  for B2B SaaS or high-ACV demand capture. Triggers on: "Google Ads", "PPC
  forecast", "Performance Max", "gclid offline conversions", "Quality Score",
  "negative keywords", "search term audit".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: demand-gen
  tags: [google-ads, ppc, search, pmax, gclid, paid-search, demand-gen]
  related_skills: [paid-advertising, landing-pages, attribution, tracking-plan, a-b-testing]
  frameworks:
    - "Google Ads Help — Performance Max & Brand Exclusions"
    - "Google Ads Help — Quality Score Diagnostics (CTR, Ad Relevance, LP Experience)"
    - "Google Ads Help — Enhanced Conversions for Leads & Offline Conversion Import (gclid)"
    - "Brad Geddes — Advanced Google Ads Testing & Search-Term Mining"
---

# Google Ads Playbook (B2B)

## Overview

Google Ads captures existing buyer intent, but B2B accounts routinely burn 30–50% of budget on consumer-intent queries, unexcluded brand terms inside Performance Max, and optimizing bidding algorithms on top-of-funnel form fills instead of qualified pipeline.

This playbook structures B2B Google Ads around intent-tiered Search campaigns, constrained Performance Max asset groups, component-level Quality Score fixes, `gclid`-keyed offline CRM conversion imports, and 30.44-day pacing math.

## When to Use

- Launching or restructuring B2B Google Search and Performance Max campaigns
- Auditing wasted spend via search-term mining and negative keyword lists
- Diagnosing low Quality Score (`< 7/10`) across Expected CTR, Ad Relevance, and Landing Page Experience
- Implementing `gclid` offline conversion sync from HubSpot/Salesforce SQLs and Closed-Won deals
- Modeling PPC unit economics, break-even CPC/CVR, and `-20%` / `base` / `+30%` budget scenarios

Do NOT use for:
- Cross-platform budget allocation across LinkedIn, Meta, and Google — use `paid-advertising`
- Paid social audience and dark-social demand creation — use `paid-social-strategy`

## Authoritative Foundations

- **Google Ads Help — Performance Max & Brand Exclusions.** PMax blends Search, Display, YouTube, Discover, and Gmail. Without account-level Brand Exclusions and URL expansion limits, PMax cannibalizes branded search and inflates apparent ROAS.
- **Google Ads Help — Quality Score Diagnostics.** Quality Score (1–10) decomposes into Expected CTR, Ad Relevance, and Landing Page Experience. Fixing the lowest-rated component reduces CPC without cutting bids.
- **Google Ads Help — Offline Conversion Import (`gclid`) & Enhanced Conversions for Leads.** Capturing `gclid` at form submit and importing SQL/Opportunity/Closed-Won milestones shifts Smart Bidding toward revenue instead of junk leads.
- **Brad Geddes — Search-Term Mining & Intent Tiering.** Separating Brand, High-Intent Category, and Competitor terms into distinct campaigns prevents high-volume generic queries from starving exact-match high-intent budgets.

## Step-by-Step Process

### Phase 1: Intent-Tiered Search Architecture

1. Split Search into isolated campaigns by intent and economics:
   - **Brand Defense:** Exact/Phrase on brand + product terms; cap impression share loss to budget at `< 5%`; separate reporting from non-brand.
   - **High-Intent Non-Brand (Category/Problem):** Exact + Phrase match on bottom-of-funnel queries (`[category] software`, `[problem] platform`).
   - **Competitor / Alternatives:** Exact + Phrase on `[competitor] alternative`, `[competitor] vs`; route to dedicated comparison landing pages.
2. Apply shared negative keyword lists at launch (jobs/careers, free/open-source if paid-only, login/support, consumer modifiers).
3. Run weekly search-term mining (`assets/search-terms-negative-audit.csv`) to promote converting queries to Exact match and negate non-ICP spend.

### Phase 2: Performance Max (PMax) Guardrails

1. Enable **Brand Exclusions** on every non-brand PMax campaign so PMax cannot claim branded search conversions.
2. Disable Final URL Expansion (or restrict via URL rules) until core landing pages prove `>= 3%` LP CVR.
3. Segment Asset Groups by ICP/use case, attach Customer Match + high-intent custom segment signals, and supply full asset specs (15 headlines, 5 descriptions, landscape/square images, video).

### Phase 3: Quality Score Diagnosis

1. Pull keyword-level `Quality Score`, `Expected CTR`, `Ad Relevance`, and `Landing Page Experience` (`Below Average`, `Average`, `Above Average`).
2. Remediate the weakest component first:
   - **Expected CTR Below Average:** Tighten match types, put primary keyword in Headline 1, add concrete numbers/proof in RSAs.
   - **Ad Relevance Below Average:** Split bloated ad groups (`> 15` keywords) into tight thematic clusters (`3–8` keywords).
   - **LP Experience Below Average:** Match H1 to query intent, remove above-the-fold form friction, target LCP `< 2.5s`.

### Phase 4: `gclid` Offline Conversion Sync & Value-Based Bidding

1. Capture `gclid` (and `gbraid`/`wbraid`) in hidden form fields and persist onto CRM Lead/Contact/Opportunity records (`assets/offline-conversion-sync-gclid.sql`).
2. Import **SQL / Qualified Opportunity** (primary bidding goal once `>= 30` SQLs/month) and **Closed-Won** (secondary or value-based ROAS signal) within the 90-day `gclid` window.
3. Keep raw form-fill conversions as **Secondary** once SQL volume is sufficient so Smart Bidding stops chasing cheap spam leads.

### Phase 5: PPC Math, Forecasting & Write-Safety Guardrails

1. Run `scripts/ppc-forecast.py` on `assets/ppc-scenario-inputs.json` (uses `30.44` days/month) to establish daily budget, break-even CPC/CVR, CAC, ROAS, and `-20%` / `base` / `+30%` sensitivity scenarios.
2. **Write-safety guardrails before mutating live campaigns:**
   - Verify daily budget cap (`monthly_budget / 30.44`) and account-level spend limit before applying changes.
   - Confirm Brand Exclusion list is attached to all non-brand PMax campaigns.
   - Confirm Primary conversion action is SQL/Opportunity (not unvalidated PageView/click) before enabling tCPA or tROAS.

## Output Format

Deliver a structured markdown plan matching `templates/output-template.md`:
1. `## Context`
2. `## Summary`
3. `## Campaign Architecture & Intent Tiers`
4. `## Performance Max & Brand Exclusion Guardrails`
5. `## Quality Score & Search-Term Negative Ops`
6. `## Offline Conversion Sync (gclid)`
7. `## PPC Unit Economics & 3-Scenario Forecast`
8. `## Write-Safety & Launch Checklist`

## Quality Check

- [ ] Search campaigns separate Brand, High-Intent Non-Brand, and Competitor tiers
- [ ] Performance Max has Brand Exclusions enabled and URL expansion constrained
- [ ] Quality Score remediation maps to Expected CTR, Ad Relevance, or LP Experience
- [ ] `gclid` offline conversion sync imports SQL/Opportunity and Closed-Won events
- [ ] PPC forecast reconciles `30.44`-day pacing, leads, SQLs, CAC, and ROAS across `-20%`, `base`, and `+30%`

## Common Pitfalls

1. **Running Performance Max without Brand Exclusions.** PMax cannibalizes branded search and inflates blended ROAS while starving net-new pipeline. Fix: attach Brand Exclusion lists and constrain URL expansion.
2. **Optimizing bidding to PageView or raw form fills.** Smart Bidding chases cheap clicks and junk leads instead of revenue. Fix: sync `gclid` Offline Conversion Imports for SQL/Opportunity and Closed-Won stages.
3. **Mixing Brand, Non-Brand, and Competitor intent in one campaign.** Masks true non-brand CAC and distorts Quality Score diagnostics. Fix: separate campaigns by intent tier and mine search-term negatives weekly.

## Execution Artifacts

- `references/framework-notes.md` — Intent tiers, Quality Score matrix, PMax guardrails, `gclid` sync rules
- `templates/output-template.md` — Fillable Google Ads playbook deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator with math & domain checks
- `scripts/ppc-forecast.py` — Offline stdlib PPC unit-economics & 3-scenario forecaster
- `assets/search-terms-negative-audit.csv` — Sample search-term mining & negative action log
- `assets/offline-conversion-sync-gclid.sql` — Read-only SQL export query for `gclid` OCI upload
- `assets/ppc-scenario-inputs.json` — Sample input payload for `ppc-forecast.py`
- `assets/naming-convention.yaml` — Standardized Google Ads campaign/ad-group/UTM naming spec
- `scripts/fixtures/fail-domain-rule.md` — Supporting execution artifact
- `scripts/fixtures/fail-math-or-schema.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-section.md` — Supporting execution artifact
- `scripts/fixtures/fail-placeholders.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **paid-advertising**: Cross-platform budget allocation across Google, LinkedIn, and Meta
- **landing-pages**: Conversion-rate optimization for paid search landing pages
- **attribution**: Multi-touch and CRM-to-ad-platform attribution design
- **tracking-plan**: Unified event taxonomy and consent-gated pixel governance
- **a-b-testing**: Statistically valid RSA and landing page experiment design
