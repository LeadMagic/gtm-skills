# LinkedIn Ads Playbook — Deliverable

## Context
- **Company / Product:** [Company Name — Product]
- **Owner:** [Owner Name]
- **Date:** [YYYY-MM-DD]
- **Monthly Budget:** [$Monthly Budget]
- **ABM Tier / Motion:** [abm-1-to-few / abm-1-to-many / Cold ICP]

## Summary
[One paragraph summarizing target buying committee, format mix, penetration/frequency targets, and CAPI/offline conversion setup.]

## Audience Architecture & ABM Tiering
| Segment | ABM Tier | Targeting Criteria | Audience Size | Exclusions | Expansion / LAN |
|---|---|---|---|---|---|
| [Cold_ICP_VP_Sales] | [abm-1-to-many] | [Industry + 200-2000 HC + VP/Dir Sales] | [48,000] | [Customers, Open Opps, Competitors] | OFF / OFF |
| [ABM_Tier1_Committee] | [abm-1-to-few] | [Named 120 accounts + Finance/RevOps] | [4,200] | [Customers, Employees] | OFF / OFF |

## Campaign & Format Mix
| Campaign Name | Objective | Ad Format | Monthly Budget | Bidding | Offer / CTA |
|---|---|---|---|---|---|
| [LI_Cold_TLA_Q1] | [Website Visits] | Thought Leader Ads | [$Amount] | [Max Delivery] | [Un-gated insight] |
| [LI_Mid_Doc_Q1] | [Lead Generation] | Document Ads + Lead Gen Form | [$Amount] | [Manual CPC] | [Benchmark Guide] |
| [LI_Warm_BOFU_Q1] | [Website Conversions] | Single Image + Video | [$Amount] | [Max Delivery] | [Book Demo] |

## Penetration & Frequency Guardrails
- **Target Audience Size:** [Audience Size]
- **30-Day Reach Target:** [Target Reach] ([Penetration%] penetration)
- **30-Day Frequency Band:** [Min–Maxx] (e.g., 2.5–4.0x Cold, 4.0–7.0x Warm/ABM)
- **Creative Rotation Rule:** [Rotate every 21–28 days or if frequency > 8.0x and CTR drops > 25%]

## Insight Tag, CAPI & Offline Conversion Sync (li_fat_id)
- **Insight Tag Status:** [Deployed sitewide via consent-gated GTM]
- **LinkedIn CAPI Events:** [Lead_Submitted, Demo_Requested with eventId deduplication]
- **Offline CRM Sync (`li_fat_id`):** [li_fat_id persisted to CRM; daily sync of CRM_SQL_Qualified and CRM_Closed_Won]

## 35-Point Audit Summary & Action Plan
- **Weighted Audit Score:** [Score%] ([Passed]/[Applicable] checks passed)
- **Critical Failures:** [List critical items or "None"]
- **Top Remediation Actions:**
  1. [Action 1]
  2. [Action 2]
  3. [Action 3]

## Launch & Governance Checklist
- [ ] Audience Expansion and LinkedIn Audience Network disabled on all ICP/ABM campaigns
- [ ] Formats limited to Thought Leader, Document, Single Image, Video, and Lead Gen Forms (zero Text Ads)
- [ ] 30-day penetration (`20–60%`) and frequency (`2–8x`) guardrails configured
- [ ] Insight Tag + CAPI (`eventId` dedup) + `li_fat_id` CRM sync verified
- [ ] 35-point audit scored with zero unresolved critical failures
