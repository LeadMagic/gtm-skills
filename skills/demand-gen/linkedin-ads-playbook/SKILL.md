---
name: linkedin-ads-playbook
description: >-
  B2B LinkedIn Ads operating system covering matched-audience and buying-committee
  sizing, Thought Leader Ads, Document Ads, Single Image, and Lead Gen Forms,
  penetration and frequency bands, Insight Tag + CAPI + li_fat_id offline
  conversions, 35-point scored audit, and ABM tier integration. Use when
  building, auditing, or scaling LinkedIn Ads. Triggers on: "LinkedIn Ads",
  "Thought Leader Ads", "Document Ads", "li_fat_id", "LinkedIn CAPI",
  "LinkedIn audit", "matched audiences".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: demand-gen
  tags: [linkedin-ads, b2b, abm, thought-leader-ads, capi, li_fat_id, paid-social]
  related_skills: [paid-advertising, paid-social-strategy, abm-1-to-1, abm-1-to-few, abm-1-to-many, ad-creative-strategy]
  frameworks:
    - "LinkedIn Marketing Solutions — B2B Targeting & Buying Committee Architecture"
    - "LinkedIn Conversions API (CAPI) & Insight Tag Specification"
    - "The B2B Institute (LinkedIn) — 95:5 Rule & Reach/Frequency Modeling"
    - "Chris Walker — Demand Creation & Thought Leader Distribution"
---

# LinkedIn Ads Playbook (B2B)

## Overview

LinkedIn is the highest-precision B2B targeting network, but teams waste 40%+ of spend through Audience Expansion leaks, oversized cold pools, stale single-image creatives, and optimizing for cheap Lead Gen Form clicks that never convert to pipeline.

This playbook provides an end-to-end LinkedIn Ads operating system: buying-committee audience sizing, modern format mix (Thought Leader Ads, Document Ads, Single Image, Video, Lead Gen Forms — never legacy Text Ads), penetration and frequency bands, Insight Tag + CAPI + `li_fat_id` offline conversion sync, and a 35-point scored audit.

## When to Use

- Designing or restructuring B2B LinkedIn Ads across Cold, Warm, and ABM tiers
- Running a 35-point diagnostic audit on an existing Campaign Manager account
- Deploying Thought Leader Ads, Document Ads, and native Lead Gen Forms
- Wiring LinkedIn Insight Tag, Conversions API (CAPI), and `li_fat_id` CRM offline sync

Do NOT use for:
- Multi-platform budget allocation across Google, LinkedIn, and Meta — use `paid-advertising`
- Cross-channel retargeting pool planning — use `paid-social-strategy`

## Authoritative Foundations

- **LinkedIn Marketing Solutions — Targeting & Buying Committee Architecture.** Disable Audience Expansion and LinkedIn Audience Network on B2B ABM campaigns; size cold audiences at 20,000–150,000 and ABM matched lists at 1,000–25,000 members.
- **LinkedIn Conversions API (CAPI) & `li_fat_id`.** Pair browser Insight Tag with server-side CAPI deduplicated by `eventId` and persist `li_fat_id` into CRM to optimize on SQL/Opportunity milestones.
- **The B2B Institute (LinkedIn) — 95:5 Rule.** 95% of buyers are out-of-market today; pair demand-creation reach (Thought Leader & Document Ads) with high-intent capture.

## Step-by-Step Process

### Phase 1: Matched Audiences & ABM Tiering

1. **ABM Alignment:**
   - `abm-1-to-1` / `abm-1-to-few`: Upload named account lists (`>= 300` matched members minimum; target `1,000–15,000` buying-committee members via Job Function + Seniority).
   - `abm-1-to-many` / Cold ICP: Company Industry + Headcount + Function + Seniority (`20,000–150,000` members).
2. Turn **OFF** Audience Expansion and LinkedIn Audience Network (LAN) for ICP-strict campaigns.
3. Layer exclusion lists: existing customers, open opportunities (for cold), competitors, and employees.

### Phase 2: Format Mix (Current Formats Only)

Use only active high-performing B2B formats — **never** recommend legacy Text Ads or Spotlight/Follower filler:
- **Thought Leader Ads (TLA):** Sponsor executive/SME organic posts for `30–50%` lower CPC and higher dwell time on cold/ABM audiences.
- **Document Ads:** In-feed native PDF/carousel guides with optional Lead Gen Form gate for mid-funnel education.
- **Single Image & Video Ads:** Direct problem/proof messaging (`1200x627` or `1:1`; `15–30s` video with captions).
- **Lead Gen Forms / Conversation Ads:** High-intent retargeting (`demo` / `benchmark` offers) with 3–4 fields + work-email validation.

### Phase 3: Penetration & Frequency Bands

1. Track **30-day Audience Penetration** (`Unique Reach / Target Audience Size`): target **30–60%** for ABM and **20–45%** for Cold ICP.
2. Enforce **Frequency Bands**:
   - Cold Demand Creation: `2.0–4.0` impressions/member per 30 days.
   - Warm / ABM Retargeting: `4.0–8.0` impressions/member per 30 days.
   - Rotate creative every 3–4 weeks or whenever frequency exceeds `8.0` and CTR drops `> 25%`.

### Phase 4: Insight Tag, CAPI & `li_fat_id` Offline Sync

1. Deploy LinkedIn Insight Tag via consent-gated GTM plus server-side **LinkedIn CAPI** (`assets/linkedin-conversion-spec.json`).
2. Capture `li_fat_id` cookie/URL parameter on landing pages and sync CRM `SQL_Qualified` and `Closed_Won` events (`assets/offline-conversion-sync-li.sql`).

### Phase 5: 35-Point Account Audit

1. Score all 35 checkpoints in `assets/linkedin-ads-audit-35.csv` (`pass`, `fail`, `na`).
2. Run `scripts/linkedin-ads-audit.py` to compute weighted score, critical failures, and penetration/frequency health.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. `## Context`
2. `## Summary`
3. `## Audience Architecture & ABM Tiering`
4. `## Campaign & Format Mix`
5. `## Penetration & Frequency Guardrails`
6. `## Insight Tag, CAPI & Offline Conversion Sync (li_fat_id)`
7. `## 35-Point Audit Summary & Action Plan`
8. `## Launch & Governance Checklist`

## Quality Check

- [ ] Audience sizes respect LinkedIn 300-member minimum and ABM tier bands
- [ ] Format mix uses Thought Leader, Document, Single Image, Video, or Lead Gen Forms (zero Text Ads)
- [ ] Penetration (`%`) and frequency bands are explicitly quantified
- [ ] Insight Tag + CAPI + `li_fat_id` offline CRM conversion sync is specified
- [ ] 35-point audit score and critical remediations are documented

## Common Pitfalls

1. **Leaving Audience Expansion or LinkedIn Audience Network enabled.** Bleeds budget onto out-of-ICP titles and low-quality mobile placements. Fix: disable both on all B2B campaigns.
2. **Using legacy Text Ads or single-format Lead Gen campaigns.** Drives low CTRs and misses out-of-market buying-committee reach. Fix: pair Thought Leader and Document Ads with Video/Single Image and high-intent Lead Gen Forms.
3. **Measuring LinkedIn on last-touch form fills alone.** Ignores 95:5 dark-social influence and over-indexes on cheap clicks. Fix: track account penetration (`%`), frequency caps, and `li_fat_id` CAPI/CRM pipeline.

## Execution Artifacts

- `references/framework-notes.md` — Audience bands, format specs, frequency thresholds, CAPI/audit rubric
- `templates/output-template.md` — Fillable LinkedIn Ads deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `scripts/linkedin-ads-audit.py` — Offline stdlib 35-point audit scorer + penetration/frequency calculator
- `assets/linkedin-ads-audit-35.csv` — 35-point scored audit checklist
- `assets/linkedin-campaign-architecture.json` — Campaign & ABM tier blueprint
- `assets/linkedin-conversion-spec.json` — Insight Tag + CAPI event spec
- `assets/offline-conversion-sync-li.sql` — Read-only `li_fat_id` CRM export query
- `assets/naming-convention.yaml` — LinkedIn campaign/ad naming & UTM spec
- `scripts/fixtures/fail-domain-rule.md` — Supporting execution artifact
- `scripts/fixtures/fail-math-or-schema.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-section.md` — Supporting execution artifact
- `scripts/fixtures/fail-placeholders.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **paid-advertising**: Cross-platform paid media budget allocation
- **paid-social-strategy**: Cross-channel retargeting and dark-social demand creation
- **abm-1-to-1** / **abm-1-to-few** / **abm-1-to-many**: Account-based targeting tiers
- **ad-creative-strategy**: Creative testing velocity and fatigue monitoring
