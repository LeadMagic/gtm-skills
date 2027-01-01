---
name: meta-b2b-ads-playbook
description: >-
  Use when launching, auditing, or scaling B2B Meta Ads. Covers ABO
  audience/angle validation to CBO and Advantage+ scaling, creative volume and
  angle rotation, Pixel + Conversions API (CAPI) event_id deduplication and
  Event Match Quality, CRM offline conversions, high-intent Lead Forms with
  qualifying questions, and retargeting overlap suppression. Triggers on: "Meta
  B2B ads", "Facebook ads B2B", "Meta CAPI", "event_id deduplication", "ABO to
  CBO", "Advantage+ B2B".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: demand-gen
  tags: [meta-ads, facebook-ads, b2b, capi, event-id, abo, cbo, advantage-plus]
  related_skills: [paid-advertising, paid-social-strategy, ad-creative-strategy, tracking-plan]
  frameworks:
    - "Meta Business Help — Conversions API (CAPI) & event_id Deduplication"
    - "Meta Business Help — Advantage+ & CBO Campaign Consolidation"
    - "Meta Creative Testing — Volume & Angle Rotation Framework"
---

# Meta B2B Ads Playbook

## Overview

Meta (Facebook & Instagram) delivers 3–6x lower CPMs than LinkedIn, making it a high-leverage channel for B2B retargeting, lookalike prospecting, and high-intent lead capture. Most B2B teams fail on Meta because they optimize on raw form fills without qualifying questions, skip `event_id` deduplication between Pixel and CAPI, or scale Advantage+ before validating creative angles in ABO.

This playbook structures B2B Meta Ads from ABO validation through CBO/Advantage+ scaling, enforces Pixel + CAPI deduplication and CRM offline conversion sync, and models margin-adjusted ROAS.

## When to Use

- Launching or scaling B2B Meta Ads for SaaS, services, or high-ACV demand gen
- Migrating from Ad-Set Budget Optimization (ABO) tests to CBO and Advantage+
- Auditing Meta Pixel + Conversions API (CAPI) `event_id` deduplication and Event Match Quality
- Designing high-intent Instant Lead Forms that filter out consumer/junk leads

Do NOT use for:
- Cross-platform budget allocation across Google, LinkedIn, and Meta — use `paid-advertising`
- Multi-channel retargeting pool sizing across platforms — use `paid-social-strategy`

## Authoritative Foundations

- **Meta Conversions API (CAPI) & Deduplication.** Send identical `event_name` and `event_id` from both browser Pixel and server-side CAPI so Meta deduplicates within the 48-hour window while recovering 15–30% ad-blocker loss.
- **Meta CBO & Advantage+ Consolidation.** Validate creative angles in ABO (`assets/meta-abo-cbo-roadmap.csv`), then graduate winners into consolidated CBO or Advantage+ campaigns once ad sets exit learning (`>= 50` optimization events/week).
- **Meta Creative Volume & Angle Rotation.** Pair broad/lookalike targeting with 3–5 distinct creative angles per ad set and rotate every 14–21 days before frequency degrades CTR.

## Step-by-Step Process

### Phase 1: ABO Validation → CBO Consolidation → Advantage+ Scaling

1. **ABO Testing (`Week 1–3`):** Isolate 1 audience or creative angle per ad set (`$50–$150/day` per ad set). Kill variants with CPL `> 2x` target after `1,500+` impressions.
2. **CBO Consolidation (`Week 4+`):** Move winning ad sets (`>= 50` conversions/week or `>= 15` qualified leads/week) into a single CBO campaign so Meta's algorithm shifts budget dynamically.
3. **Advantage+ Scaling:** Feed validated winning creatives + Customer Match / 1%–3% Lookalike signals into Advantage+ once CAPI SQL/QualifiedLead feedback is live.

### Phase 2: Creative Volume & Angle Rotation

1. Maintain `3–5` active formats/angles per ad set: founder/operator talking-head video, product UI demo, customer proof card, and contrarian benchmark graphic.
2. Monitor frequency (`> 3.5` on prospecting, `> 7.0` on retargeting) and CTR decay; swap new hooks every `14–21` days.

### Phase 3: Pixel + CAPI (`event_id`) & CRM Offline Conversions

1. Deploy Meta Pixel (consent-gated) paired with server-side CAPI (`assets/meta-capi-event-spec.json`).
2. Enforce `event_id` deduplication on every browser+server event and pass match keys (`em`, `ph`, `fbp`, `fbc`, `external_id`) to achieve Event Match Quality (`EMQ`) `>= 6.0`.
3. Sync CRM `CRM_SQL_Qualified` and `CRM_Closed_Won` offline events (`assets/offline-conversion-sync-meta.sql`) within the 7-day/28-day attribution window.

### Phase 4: High-Intent Lead Forms & Overlap Suppression

1. Configure Instant Forms with **Higher Intent** (review screen), **3–4 qualifying questions** (`assets/lead-form-qualification-rubric.csv`: work email, company headcount, role, timeline), and conditional routing that disqualifies non-ICP respondents.
2. Enforce **Retargeting Overlap Suppression**: exclude existing customers, open opportunities, 30-day converters, and suppress cold prospecting audiences from warm retargeting pools (`< 20%` audience overlap).

### Phase 5: Margin-Adjusted ROAS & CAPI Validation

1. Run `scripts/meta-roas-capi-check.py assets/meta-capi-event-spec.json --json` to validate CAPI event/deduplication compliance and compute margin-adjusted ROAS (`(Won_ARR * Gross_Margin) / Spend`) and CAC.

## Output Format

Deliver a structured markdown plan matching `templates/output-template.md`:
1. `## Context`
2. `## Summary`
3. `## ABO to CBO & Advantage+ Progression`
4. `## Creative Volume & Angle Rotation`
5. `## Pixel, CAPI Deduplication (event_id) & Offline Sync`
6. `## High-Intent Lead Forms & Overlap Suppression`
7. `## Margin-Adjusted ROAS & CAC Forecast`
8. `## Launch & Governance Checklist`

## Quality Check

- [ ] ABO → CBO → Advantage+ graduation criteria and kill rules are explicit
- [ ] CAPI specification includes `event_id` deduplication and EMQ `>= 6.0` match keys
- [ ] Instant Lead Forms include qualifying questions and work-email filtering
- [ ] Retargeting overlap suppression excludes customers and recent converters
- [ ] Margin-adjusted ROAS and CAC reconcile mathematically

## Common Pitfalls

1. **Scaling Advantage+ before validating creative angles in ABO.** Wastes spend on unvetted hooks and starves winning ad sets. Fix: graduate angles from ABO only after hitting target CPL/CPA with sufficient conversion volume.
2. **Missing `event_id` deduplication between Pixel and CAPI.** Double-counts conversions and corrupts Meta bidding optimization. Fix: pass identical `event_name` and `event_id` from browser Pixel and server CAPI, maintaining EMQ >= 6.0.
3. **Unqualified Instant Lead Forms.** Floods SDRs with personal emails and non-ICP submissions. Fix: require 2–3 qualifying questions and work-email filtering before routing to CRM.

## Execution Artifacts

- `references/framework-notes.md` — ABO/CBO rules, CAPI `event_id` spec, Lead Form rubric, margin-ROAS math
- `templates/output-template.md` — Fillable Meta B2B deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `scripts/meta-roas-capi-check.py` — Offline stdlib CAPI validator & margin-adjusted ROAS calculator
- `assets/meta-capi-event-spec.json` — Sample CAPI spec + unit-economics payload
- `assets/meta-abo-cbo-roadmap.csv` — Stage-gate progression roadmap
- `assets/lead-form-qualification-rubric.csv` — High-intent Lead Form question & routing rubric
- `assets/offline-conversion-sync-meta.sql` — Read-only Meta CAPI offline conversion export query
- `assets/naming-convention.yaml` — Standardized Meta campaign/ad-set/ad naming & UTM spec
- `scripts/fixtures/fail-domain-rule.md` — Supporting execution artifact
- `scripts/fixtures/fail-math-or-schema.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-section.md` — Supporting execution artifact
- `scripts/fixtures/fail-placeholders.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **paid-advertising**: Cross-platform paid media budget allocation
- **paid-social-strategy**: Cross-channel retargeting pool planning
- **ad-creative-strategy**: Creative testing velocity and fatigue detection
- **tracking-plan**: Unified event taxonomy and consent-gated pixel governance
