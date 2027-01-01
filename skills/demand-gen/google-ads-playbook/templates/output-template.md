# Google Ads Playbook — Deliverable

## Context
- **Company / Product:** [Company Name — Product]
- **Owner:** [Owner Name]
- **Date:** [YYYY-MM-DD]
- **Monthly Budget:** [$Monthly Budget]
- **ACV / Sales Cycle:** [$ACV] / [Sales Cycle Days]

## Summary
[One paragraph summarizing the B2B Google Ads architecture, primary intent tiers, offline conversion strategy, and target CAC/ROAS outcomes.]

## Campaign Architecture & Intent Tiers
| Campaign Name | Intent Tier | Match Types | Bidding Strategy | Monthly Budget | Daily Budget (30.44d) | Primary KPI |
|---|---|---|---|---|---|---|
| [Brand_Search_NA] | Brand Defense | Exact, Phrase | [Target IS 90%] | [$Amount] | [$Daily] | [IS / Cost per SQL] |
| [NonBrand_Category_NA] | High-Intent Category | Exact, Phrase | [tCPA / Max Conv] | [$Amount] | [$Daily] | [Cost per SQL] |
| [Competitor_Alt_NA] | Competitor | Exact, Phrase | [Manual CPC / tCPA] | [$Amount] | [$Daily] | [Cost per SQL] |

## Performance Max & Brand Exclusion Guardrails
- **Brand Exclusion List Applied:** [Yes — Brand List Name attached to all non-brand PMax campaigns]
- **Final URL Expansion:** [Disabled / Restricted to /solutions/ and /use-cases/]
- **Audience Signals:** [Customer Match closed-won list + Custom Intent keywords]
- **Asset Group Coverage:** [15 headlines, 5 descriptions, 1.91:1 + 1:1 images, 15–30s video]

## Quality Score & Search-Term Negative Ops
- **Weekly Search-Term Mining Cadence:** [Day of week + owner]
- **Shared Negative Lists:** [Consumer intent, Careers/Jobs, Free/Open-Source, Login/Support]
- **Quality Score Remediation Plan:**
  - Expected CTR (`Below Average`): [Specific headline/match-type action]
  - Ad Relevance (`Below Average`): [Ad-group split action]
  - LP Experience (`Below Average`): [H1 alignment, form reduction, LCP target]

## Offline Conversion Sync (gclid)
- **Click ID Capture:** [gclid / gbraid / wbraid persisted in hidden fields to CRM]
- **Primary Bidding Event:** [CRM_SQL_Qualified (90-day gclid window)]
- **Secondary / Value Event:** [CRM_Closed_Won with deal value]
- **Sync Mechanism & Cadence:** [Daily warehouse SQL export / native CRM OCI]

## PPC Unit Economics & 3-Scenario Forecast
Assumptions: CPC = `[$CPC]`, CTR = `[CTR%]`, LP CVR = `[LP_CVR%]`, SQL Rate = `[SQL_Rate%]`, Win Rate = `[Win_Rate%]`, ACV = `[$ACV]`.

| Scenario | Monthly Spend | Daily Budget | Clicks | Leads | SQLs | Won Deals | Won ARR | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | [$Spend_-20] | [$Daily_-20] | [Clicks_-20] | [Leads_-20] | [SQLs_-20] | [Deals_-20] | [$ARR_-20] | [$CPL_-20] | [$CAC_-20] | [ROAS_-20x] |
| Base (100%) | [$Spend_Base] | [$Daily_Base] | [Clicks_Base] | [Leads_Base] | [SQLs_Base] | [Deals_Base] | [$ARR_Base] | [$CPL_Base] | [$CAC_Base] | [ROAS_Basex] |
| Scale (+30%) | [$Spend_+30] | [$Daily_+30] | [Clicks_+30] | [Leads_+30] | [SQLs_+30] | [Deals_+30] | [$ARR_+30] | [$CPL_+30] | [$CAC_+30] | [ROAS_+30x] |

- **Break-Even CPC:** `[$BreakEvenCPC]`
- **Break-Even LP CVR:** `[BreakEvenCVR%]`

## Write-Safety & Launch Checklist
- [ ] Brand Exclusion list verified on every non-brand PMax campaign
- [ ] Primary conversion action set to SQL/Opportunity (raw form fills set to Secondary)
- [ ] Daily budget caps reconciled against `monthly_budget / 30.44`
- [ ] Shared negative keyword lists attached to all Search campaigns
- [ ] `gclid` persistence verified end-to-end from landing page to CRM opportunity
