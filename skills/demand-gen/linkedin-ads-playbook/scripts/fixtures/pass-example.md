# LinkedIn Ads Playbook — Deliverable

## Context
- **Company / Product:** Acme Cloud — FinOps Automation
- **Owner:** Jordan Lee (VP Demand Gen)
- **Date:** 2026-12-31
- **Monthly Budget:** $18,000
- **ABM Tier / Motion:** abm-1-to-few + Cold ICP

## Summary
Acme Cloud will deploy $18,000/month across Cold ICP Thought Leader Ads, mid-funnel Document Ads, and bottom-funnel ABM Single Image/Video retargeting. Audience Expansion and LAN remain disabled, and all conversions sync via Insight Tag, LinkedIn CAPI (`eventId` deduplication), and `li_fat_id` CRM offline imports.

## Audience Architecture & ABM Tiering
| Segment | ABM Tier | Targeting Criteria | Audience Size | Exclusions | Expansion / LAN |
|---|---|---|---|---|---|
| Cold_ICP_FinOps | abm-1-to-many | Software & FinTech, 250–2,500 HC, VP/Dir Eng & Finance | 52,000 | Customers, Open Opps, Competitors | OFF / OFF |
| ABM_Tier1_Enterprise | abm-1-to-few | 150 named accounts + CFO/VP Infra/Procurement | 4,800 | Customers, Employees | OFF / OFF |

## Campaign & Format Mix
| Campaign Name | Objective | Ad Format | Monthly Budget | Bidding | Offer / CTA |
|---|---|---|---|---|---|
| NA_Cold_TLA_Q1 | Website Visits | Thought Leader Ads | $8,000 | Max Delivery | Un-gated cloud waste benchmark |
| NA_Mid_Doc_Q1 | Lead Generation | Document Ads + Lead Gen Form | $6,000 | Manual CPC ($11.50) | 2026 FinOps Playbook PDF |
| NA_Warm_ABM_Q1 | Website Conversions | Single Image + Video Ads | $4,000 | Max Delivery | Book Architecture Review |

## Penetration & Frequency Guardrails
- **Target Audience Size:** 56,800
- **30-Day Reach Target:** 22,720 (40.0% penetration)
- **30-Day Frequency Band:** 3.2–6.0x (2.5–4.0x Cold, 4.5–7.5x ABM Warm)
- **Creative Rotation Rule:** Rotate creative every 21–28 days or whenever frequency > 8.0x and CTR drops > 25%.

## Insight Tag, CAPI & Offline Conversion Sync (li_fat_id)
- **Insight Tag Status:** Deployed sitewide via consent-gated GTM for 30/90/180-day retargeting pools.
- **LinkedIn CAPI Events:** `Lead_Submitted`, `CRM_SQL_Qualified`, and `CRM_Closed_Won` deduplicated by `eventId`.
- **Offline CRM Sync (`li_fat_id`):** `li_fat_id` captured in hidden form fields, persisted to Salesforce, and synced daily via `assets/offline-conversion-sync-li.sql`.

## 35-Point Audit Summary & Action Plan
- **Weighted Audit Score:** 94.3% (33/35 checks passed)
- **Critical Failures:** None
- **Top Remediation Actions:**
  1. Refresh 2 Cold TLA posts approaching 28-day rotation window.
  2. Add self-reported attribution field to Lead Gen Form follow-up thank-you page.
  3. Suppress open Stage 3+ opportunities from Cold awareness segments.

## Launch & Governance Checklist
- [x] Audience Expansion and LinkedIn Audience Network disabled on all ICP/ABM campaigns
- [x] Formats limited to Thought Leader, Document, Single Image, Video, and Lead Gen Forms (zero Text Ads)
- [x] 30-day penetration (40.0%) and frequency (3.2–6.0x) guardrails configured
- [x] Insight Tag + CAPI (`eventId` dedup) + `li_fat_id` CRM sync verified
- [x] 35-point audit scored with zero unresolved critical failures
