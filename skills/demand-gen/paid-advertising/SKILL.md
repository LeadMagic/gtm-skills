---
name: paid-advertising
description: >-
  Cross-platform B2B paid media allocator and governance hub across Google Ads,
  LinkedIn Ads, Meta B2B Ads, TikTok, and programmatic. Use when allocating
  total paid media budget across channels, modeling blended CAC and
  margin-adjusted ROAS scenarios, or governing cross-channel attribution and
  creative rotation. Triggers on: "paid ads", "paid media allocator", "ad
  budget allocation", "blended CAC", "cross-platform paid acquisition".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.1.0"
  author: jesse
  category: demand-gen
  tags: [paid-ads, allocator, budget, roas, cac, linkedin, google, meta]
  related_skills: [google-ads-playbook, linkedin-ads-playbook, meta-b2b-ads-playbook, paid-social-strategy, ad-creative-strategy, tracking-plan, attribution]
  frameworks:
    - "Google Ads — Intent Capture & Performance Max Brand Exclusions"
    - "LinkedIn Campaign Manager — Buying Committee & Thought Leader Distribution"
    - "Meta Advantage+ & CAPI — Margin-Adjusted ROAS & Consolidation"
    - "The B2B Institute (LinkedIn) — 95:5 Rule & Blended Payback"
---

# Paid Advertising — Cross-Platform Allocator & Governance Hub

## Overview

B2B paid acquisition fails when teams manage Google, LinkedIn, and Meta in isolated silos—over-funding high-CPL awareness without intent capture, double-counting branded conversions, or scaling budgets without margin-adjusted ROAS guardrails.

This skill serves as the **Cross-Platform Paid Media Allocator & Governance Hub**. It allocates total budget across channels by ACV and buyer intent, models blended CAC and `-20%` / `base` / `+30%` scenarios, enforces unified UTMs and server-side conversion tracking, and routes channel execution to the dedicated playbooks (`google-ads-playbook`, `linkedin-ads-playbook`, `meta-b2b-ads-playbook`).

## When to Use

- Allocating quarterly or monthly paid media budget across Google, LinkedIn, and Meta
- Modeling blended CAC, break-even ROAS, and margin-adjusted ROAS across channel mixes
- Establishing cross-platform pixel/CAPI, UTM, and CRM pipeline attribution governance

Do NOT use for deep single-platform execution — route directly to:
- **Search / PMax / `gclid` OCI:** `google-ads-playbook`
- **Buying-committee ABM / Thought Leader Ads / `li_fat_id`:** `linkedin-ads-playbook`
- **ABO → CBO → Advantage+ / `event_id` CAPI:** `meta-b2b-ads-playbook`

## Authoritative Foundations

- **Google Ads — Intent Capture & Brand Exclusions.** Capture existing demand via Search while excluding brand terms from PMax so non-brand ROAS is uninflated (`google-ads-playbook`).
- **LinkedIn Campaign Manager — Buying Committee Distribution.** Reach the 95% out-of-market buying committee with Thought Leader Ads, Document Ads, Single Image, Video, and Lead Gen Forms — never legacy Text Ads (`linkedin-ads-playbook`).
- **Meta Advantage+ & CAPI.** Pair lower-CPM retargeting and lookalike prospecting with `event_id`-deduplicated CAPI and margin-adjusted ROAS gates (`meta-b2b-ads-playbook`).

## Step-by-Step Process

### Phase 1: Channel Selection & Budget Allocation by ACV

| Channel | Primary Role | Recommended Share (`$10K+` ACV) | Min Monthly Budget | Execution Playbook |
|---|---|---|---|---|
| **Google Ads** | High-intent demand capture (Search + PMax) | `30–45%` | `$3,000/mo` | `google-ads-playbook` |
| **LinkedIn Ads** | Precision ICP & ABM demand creation (TLA, Doc, Image) | `35–50%` | `$3,000/mo` | `linkedin-ads-playbook` |
| **Meta B2B Ads** | Low-CPM retargeting & lookalike prospecting | `15–25%` | `$1,500/mo` | `meta-b2b-ads-playbook` |
| **TikTok / Programmatic** | Incremental reach after core 3 are profitable | `0–15%` | `$2,000/mo` | `paid-social-strategy` |

### Phase 2: Blended Unit Economics & Scenario Modeling

1. Populate `assets/channel-budget-scenarios.csv` with per-channel `monthly_spend`, `cpc`, `lp_cvr`, `sql_rate`, `win_rate`, `acv`, and `gross_margin`.
2. Run `scripts/paid-media-roas-scenarios.py assets/channel-budget-scenarios.csv --json` to compute blended CAC, break-even ROAS (`1 / gross_margin`), margin-adjusted ROAS, and `-20%` / `base` / `+30%` budget scenarios.

### Phase 3: Cross-Platform Tracking & Attribution Governance

1. Enforce standardized UTMs (via sibling skill `tracking-plan` and its `utm-validator.py` script) across every ad URL.
2. Require server-side conversion syncs on all active platforms: Google `gclid` OCI, LinkedIn CAPI + `li_fat_id`, and Meta CAPI with `event_id` deduplication.
3. Measure **Cost per SQL**, **Cost per Opportunity**, **Blended CAC**, and **Margin-Adjusted ROAS** in CRM rather than optimizing on platform-reported CPL.

### Phase 4: Creative Velocity & Reallocation Cadence

1. Maintain `3–5` active creative variants per ad set/campaign and rotate every `14–28` days (`ad-creative-strategy`).
2. Reallocate `10–20%` of monthly budget every 30 days toward channels beating target Margin-Adjusted ROAS (`>= 3.0x`).

## Output Format

Deliver a structured markdown plan matching `templates/output-template.md`:
1. `## Context`
2. `## Summary`
3. `## Channel Allocation & Playbook Routing`
4. `## Blended CAC & Margin-Adjusted ROAS Scenarios`
5. `## Cross-Platform Tracking & Attribution Governance`
6. `## Quality Check`
7. `## Next Steps`

## Quality Check

- [ ] Budget allocation aligns with ACV, minimum channel thresholds, and 80/20 test split
- [ ] Channel execution routes explicitly to `google-ads-playbook`, `linkedin-ads-playbook`, and `meta-b2b-ads-playbook`
- [ ] Blended CAC, break-even ROAS, and margin-adjusted ROAS reconcile across `-20%`, `base`, and `+30%`
- [ ] Server-side conversion sync (`gclid`, `li_fat_id`, Meta `event_id`) and UTM governance are enforced
- [ ] Legacy LinkedIn Text Ads are excluded in favor of Thought Leader, Document, Single Image, and Video formats

## Common Pitfalls

1. **Optimizing on platform-reported CPL instead of CRM pipeline.** Inflates spend on low-intent channels while starving high-converting programs. Fix: evaluate every channel on Cost per SQL, Blended CAC, and Margin-Adjusted ROAS.
2. **Spreading small budgets (<$3K/month/platform) across too many channels.** Prevents algorithms from exiting the learning phase. Fix: concentrate spend on 1–2 primary platforms until unit economics stabilize.
3. **Skipping server-side conversion syncs.** Browser-only pixels lose 20–40% of conversions to ad blockers and ITP. Fix: enforce Google `gclid` OCI, LinkedIn CAPI + `li_fat_id`, and Meta CAPI `event_id` deduplication.

## Execution Artifacts

- `references/framework-notes.md` — Cross-platform allocation thresholds, margin-ROAS math, and governance rules
- `templates/output-template.md` — Fillable cross-platform paid media plan template
- `scripts/check-output.py` — Tier-2 deliverable validator with scenario math checks
- `scripts/paid-media-roas-scenarios.py` — Offline stdlib cross-platform ROAS & blended CAC scenario calculator
- `assets/channel-budget-scenarios.csv` — Sample multi-channel budget & funnel input table
- `scripts/fixtures/fail-domain-rule.md` — Supporting execution artifact
- `scripts/fixtures/fail-math-or-schema.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-section.md` — Supporting execution artifact
- `scripts/fixtures/fail-placeholders.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **google-ads-playbook**: Search, PMax brand exclusions, Quality Score, and `gclid` OCI
- **linkedin-ads-playbook**: Buying-committee ABM, Thought Leader/Document Ads, `li_fat_id`, 35-point audit
- **meta-b2b-ads-playbook**: ABO→CBO→Advantage+, `event_id` CAPI dedup, high-intent Lead Forms
- **paid-social-strategy**: Cross-channel retargeting pools and dark-social demand creation
- **ad-creative-strategy**: Creative testing velocity and fatigue detection
- **tracking-plan**: Unified event taxonomy and UTM governance
- **attribution**: Multi-touch and self-reported CRM attribution
