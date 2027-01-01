# Meta B2B Ads Playbook — Deliverable

## Context
- **Company / Product:** Acme Security — Cloud Posture SaaS
- **Owner:** Taylor Brooks (Growth Lead)
- **Date:** 2026-12-31
- **Monthly Budget:** $10,000
- **Gross Margin / ACV:** 80% / $18,000

## Summary
Acme Security will validate creative angles and lookalike audiences in ABO before consolidating winners into CBO and Advantage+. Both Meta Pixel and server-side CAPI transmit `event_id` for 48-hour deduplication alongside daily CRM `CRM_SQL_Qualified` and `CRM_Closed_Won` offline syncs, targeting a 30.24x margin-adjusted ROAS and $476.19 CAC.

## ABO to CBO & Advantage+ Progression
| Phase | Campaign Type | Daily/Monthly Budget | Audience / Signal | Graduation / Kill Rule |
|---|---|---|---|---|
| Phase 1 (Weeks 1–3) | ABO Validation | $3,000/mo ($100/day) | 1% Customer LAL + Broad ICP | Graduate at >=15 leads <=1.2x CPL; kill >2x CPL at 1,500 impr |
| Phase 2 (Weeks 4–6) | CBO Consolidation | $6,000/mo ($200/day) | Top 3 winning ad sets | Exit learning at 50 events/week |
| Phase 3 (Week 7+) | Advantage+ Scaling | $10,000/mo ($328/day) | Customer Match + Broad | Scale +20% every 4 days while Margin ROAS >=3.0x |

## Creative Volume & Angle Rotation
- **Active Angles (4 per ad set):** Founder POV talking head, SOC2 compliance UI walkthrough, Customer ROI proof card, and Cost-of-breach benchmark graphic.
- **Rotation Cadence:** Swap 2 fresh hooks every 14–21 days or whenever frequency exceeds 3.5x prospecting / 7.0x retargeting.

## Pixel, CAPI Deduplication (event_id) & Offline Sync
- **Browser + Server Events:** `Lead`, `CRM_SQL_Qualified`, and `CRM_Closed_Won`.
- **Deduplication Key:** `event_id` transmitted identically from Meta Pixel and server-side CAPI.
- **Match Keys & EMQ Target:** `em`, `ph`, `fbp`, `fbc`, `external_id` — target EMQ >= 7.5.
- **Offline CRM Sync:** Daily Snowflake SQL export via `assets/offline-conversion-sync-meta.sql`.

## High-Intent Lead Forms & Overlap Suppression
- **Form Type & Qualifying Questions:** Higher Intent Instant Form with Work Email, Company Headcount, Role Seniority, and Buying Timeline.
- **Disqualification Routing:** Route `< 11` headcount or `IC_or_Student` to self-serve nurture; fast-track `Evaluating_Now` to AE calendar.
- **Overlap Suppression:** Exclude 180-day customers, 90-day open opportunities, and 30-day converters; maintain `< 20%` ad-set overlap.

## Margin-Adjusted ROAS & CAC Forecast
Assumptions: Monthly Spend = `$10,000`, CPM = `$22.00`, CTR = `1.4%`, LP CVR = `5.5%`, SQL Rate = `30.0%`, Win Rate = `20.0%`, ACV = `$18,000`, Gross Margin = `80%`.

| Metric | Value |
|---|---|
| Impressions | 454,545.5 |
| Clicks | 6,363.6 |
| Leads | 350.0 |
| SQLs | 105.0 |
| Won Deals | 21.0 |
| Won ARR | $378,000.00 |
| Gross Profit | $302,400.00 |
| CAC | $476.19 |
| Gross ROAS | 37.80x |
| Margin-Adjusted ROAS | 30.24x |

## Launch & Governance Checklist
- [x] ABO → CBO graduation criteria and kill thresholds documented
- [x] Pixel + CAPI `event_id` deduplication verified in Meta Events Manager
- [x] Instant Lead Forms set to Higher Intent with 4 qualifying questions
- [x] Customer, open-opp, and 30-day converter exclusions applied across prospecting
- [x] Margin-adjusted ROAS (30.24x) and CAC ($476.19) reconciled against 80% gross margin
