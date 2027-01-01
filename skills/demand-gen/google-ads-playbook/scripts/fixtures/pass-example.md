# Google Ads Playbook — Deliverable

## Context
- **Company / Product:** Acme RevOps — Revenue Intelligence Platform
- **Owner:** Dana Park (Head of Demand Gen)
- **Date:** 2026-12-31
- **Monthly Budget:** $15,000
- **ACV / Sales Cycle:** $24,000 / 45 days

## Summary
Acme RevOps will restructure Google Ads into isolated Brand Defense, High-Intent Non-Brand, and Competitor Search campaigns supported by a brand-excluded Performance Max campaign. All bidding optimizes on `gclid`-keyed `CRM_SQL_Qualified` offline conversions to achieve a $2,453.03 blended CAC and 9.78x ARR ROAS at $15,000/month.

## Campaign Architecture & Intent Tiers
| Campaign Name | Intent Tier | Match Types | Bidding Strategy | Monthly Budget | Daily Budget (30.44d) | Primary KPI |
|---|---|---|---|---|---|---|
| NA_Brand_Exact_Q1 | Brand Defense | Exact, Phrase | Target IS 90% | $2,000 | $65.70 | Impression Share > 90% |
| NA_NonBrand_Category_Q1 | High-Intent Category | Exact, Phrase | tCPA ($650/SQL) | $9,000 | $295.66 | Cost per SQL |
| NA_Competitor_Alt_Q1 | Competitor | Exact, Phrase | Manual CPC (capped $12) | $4,000 | $131.41 | Cost per SQL |

## Performance Max & Brand Exclusion Guardrails
- **Brand Exclusion List Applied:** Yes — `Acme_Brand_Terms_Exclusion` list attached to all non-brand PMax campaigns.
- **Final URL Expansion:** Disabled; traffic restricted strictly to `/solutions/revenue-intelligence` and `/demo`.
- **Audience Signals:** Customer Match (Closed-Won + Open SQLs) plus Custom Intent search keyword segments.
- **Asset Group Coverage:** 15 headlines, 5 descriptions, 1.91:1 and 1:1 product UI images, and two 20s native walkthrough videos.

## Quality Score & Search-Term Negative Ops
- **Weekly Search-Term Mining Cadence:** Every Tuesday by Demand Gen Manager using `assets/search-terms-negative-audit.csv`.
- **Shared Negative Lists:** `B2B_Consumer_Free_Negatives`, `Careers_Jobs_Negatives`, `Support_Login_Negatives`.
- **Quality Score Remediation Plan:**
  - Expected CTR (`Below Average`): Insert exact-match category keyword in Headline 1 and pin proof metrics in Headline 2.
  - Ad Relevance (`Below Average`): Split ad groups exceeding 8 keywords into single-theme clusters.
  - LP Experience (`Below Average`): Align landing page H1 to query, cut form to 4 fields, keep LCP < 2.2s.

## Offline Conversion Sync (gclid)
- **Click ID Capture:** `gclid`, `gbraid`, and `wbraid` captured in hidden form fields and written to Salesforce Lead and Opportunity.
- **Primary Bidding Event:** `CRM_SQL_Qualified` imported daily within the 90-day `gclid` window.
- **Secondary / Value Event:** `CRM_Closed_Won` with full ARR deal value for ROAS reporting.
- **Sync Mechanism & Cadence:** Daily Snowflake SQL export (`assets/offline-conversion-sync-gclid.sql`) via Google Ads OCI.

## PPC Unit Economics & 3-Scenario Forecast
Assumptions: CPC = `$8.50`, CTR = `4.2%`, LP CVR = `4.5%`, SQL Rate = `35.0%`, Win Rate = `22.0%`, ACV = `$24,000`.

| Scenario | Monthly Spend | Daily Budget | Clicks | Leads | SQLs | Won Deals | Won ARR | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | $12,000.00 | $394.22 | 1,411.8 | 63.53 | 22.24 | 4.89 | $117,402.35 | $188.89 | $2,453.03 | 9.78x |
| Base (100%) | $15,000.00 | $492.77 | 1,764.7 | 79.41 | 27.79 | 6.11 | $146,752.94 | $188.89 | $2,453.03 | 9.78x |
| Scale (+30%) | $19,500.00 | $640.60 | 2,294.1 | 103.24 | 36.13 | 7.95 | $190,778.82 | $188.89 | $2,453.03 | 9.78x |

- **Break-Even CPC:** `$83.16`
- **Break-Even LP CVR:** `0.46%`

## Write-Safety & Launch Checklist
- [x] Brand Exclusion list verified on every non-brand PMax campaign
- [x] Primary conversion action set to `CRM_SQL_Qualified` (raw form fills set to Secondary)
- [x] Daily budget caps reconciled against `monthly_budget / 30.44`
- [x] Shared negative keyword lists attached to all Search campaigns
- [x] `gclid` persistence verified end-to-end from landing page to CRM opportunity
