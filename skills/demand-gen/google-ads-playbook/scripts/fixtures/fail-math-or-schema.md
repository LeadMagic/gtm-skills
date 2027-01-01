# Google Ads Playbook — Deliverable

## Context
- **Company / Product:** Acme RevOps — Revenue Intelligence Platform
- **Owner:** Dana Park
- **Date:** 2026-12-31
- **Monthly Budget:** $15,000

## Summary
Acme RevOps will run Search and PMax campaigns with offline SQL conversion imports.

## Campaign Architecture & Intent Tiers
| Campaign Name | Intent Tier | Match Types | Bidding Strategy | Monthly Budget | Daily Budget (30.44d) | Primary KPI |
|---|---|---|---|---|---|---|
| NA_NonBrand_Category_Q1 | High-Intent Category | Exact, Phrase | tCPA | $15,000 | $492.77 | Cost per SQL |

## Performance Max & Brand Exclusion Guardrails
- **Brand Exclusion List Applied:** Yes — `Acme_Brand_Terms_Exclusion` attached to all PMax campaigns.

## Quality Score & Search-Term Negative Ops
- **Weekly Search-Term Mining Cadence:** Weekly negative keyword review every Tuesday.

## Offline Conversion Sync (gclid)
- **Click ID Capture:** `gclid` captured and synced daily for `CRM_SQL_Qualified` events.

## PPC Unit Economics & 3-Scenario Forecast
Assumptions: CPC = `$8.50`, CTR = `4.2%`, LP CVR = `4.5%`, SQL Rate = `35.0%`, Win Rate = `22.0%`, ACV = `$24,000`.

| Scenario | Monthly Spend | Daily Budget | Clicks | Leads | SQLs | Won Deals | Won ARR | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | $12,000.00 | $394.22 | 1,411.8 | 63.53 | 22.24 | 4.89 | $117,402.35 | $188.89 | $2,453.03 | 9.78x |
| Base (100%) | $15,000.00 | $900.00 | 3,000.0 | 79.41 | 27.79 | 6.11 | $146,752.94 | $50.00 | $500.00 | 9.78x |
| Scale (+30%) | $19,500.00 | $640.60 | 2,294.1 | 103.24 | 36.13 | 7.95 | $190,778.82 | $188.89 | $2,453.03 | 9.78x |

## Write-Safety & Launch Checklist
- [x] Brand Exclusion list verified on PMax
