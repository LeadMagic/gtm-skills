# Meta B2B Ads Playbook — Deliverable

## Context
- **Company / Product:** [Company Name — Product]
- **Owner:** [Owner Name]
- **Date:** [YYYY-MM-DD]
- **Monthly Budget:** [$Monthly Budget]
- **Gross Margin / ACV:** [Gross Margin%] / [$ACV]

## Summary
[One paragraph summarizing the Meta B2B ABO-to-CBO progression, creative angle plan, Pixel + CAPI event_id deduplication, and margin-adjusted ROAS target.]

## ABO to CBO & Advantage+ Progression
| Phase | Campaign Type | Daily/Monthly Budget | Audience / Signal | Graduation / Kill Rule |
|---|---|---|---|---|
| Phase 1 (Weeks 1–3) | ABO Validation | [$ABO Budget] | [1% LAL + Broad ICP] | [Graduate at >=15 leads <=1.2x CPL; kill >2x CPL] |
| Phase 2 (Weeks 4–6) | CBO Consolidation | [$CBO Budget] | [Top 3 winning ad sets] | [Exit learning at 50 events/wk] |
| Phase 3 (Week 7+) | Advantage+ Scaling | [$Adv+ Budget] | [Customer Match + Broad] | [Scale +20% while Margin ROAS >=3.0x] |

## Creative Volume & Angle Rotation
- **Active Angles (`3–5` per ad set):** [Founder POV video, Product UI demo, Customer proof card, Benchmark graphic]
- **Rotation Cadence:** [Every 14–21 days or when frequency > 3.5x prospecting / 7.0x retargeting]

## Pixel, CAPI Deduplication (event_id) & Offline Sync
- **Browser + Server Events:** [Lead, CRM_SQL_Qualified, CRM_Closed_Won]
- **Deduplication Key:** [event_id transmitted identically from Pixel and CAPI]
- **Match Keys & EMQ Target:** [em, ph, fbp, fbc, external_id — target EMQ >= 6.0]
- **Offline CRM Sync:** [Daily SQL/Closed-Won export via assets/offline-conversion-sync-meta.sql]

## High-Intent Lead Forms & Overlap Suppression
- **Form Type & Qualifying Questions:** [Higher Intent form with Work Email, Headcount, Role, Timeline]
- **Disqualification Routing:** [Route <11 headcount or non-ICP roles to self-serve/nurture]
- **Overlap Suppression:** [Exclude 180d customers, 90d open opps, 30d converters; <20% ad-set overlap]

## Margin-Adjusted ROAS & CAC Forecast
Assumptions: Monthly Spend = `[$Spend]`, CPM = `[$CPM]`, CTR = `[CTR%]`, LP CVR = `[LP_CVR%]`, SQL Rate = `[SQL_Rate%]`, Win Rate = `[Win_Rate%]`, ACV = `[$ACV]`, Gross Margin = `[Margin%]`.

| Metric | Value |
|---|---|
| Impressions | [Impressions] |
| Clicks | [Clicks] |
| Leads | [Leads] |
| SQLs | [SQLs] |
| Won Deals | [Won Deals] |
| Won ARR | [$Won ARR] |
| Gross Profit | [$Gross Profit] |
| CAC | [$CAC] |
| Gross ROAS | [Gross ROASx] |
| Margin-Adjusted ROAS | [Margin ROASx] |

## Launch & Governance Checklist
- [ ] ABO → CBO graduation criteria and kill thresholds documented
- [ ] Pixel + CAPI `event_id` deduplication verified in Meta Events Manager
- [ ] Instant Lead Forms set to Higher Intent with 3–4 qualifying questions
- [ ] Customer, open-opp, and 30-day converter exclusions applied across prospecting
- [ ] Margin-adjusted ROAS and CAC reconciled against gross margin
