# Google Ads Playbook — Deliverable

## Context
- **Company / Product:** Acme RevOps — Revenue Intelligence Platform
- **Owner:** Dana Park
- **Date:** 2026-12-31
- **Monthly Budget:** $15,000

## Summary
Acme RevOps will run Search and PMax campaigns with broad targeting.

## Campaign Architecture & Intent Tiers
| Campaign Name | Intent Tier | Match Types | Bidding Strategy | Monthly Budget | Daily Budget (30.44d) | Primary KPI |
|---|---|---|---|---|---|---|
| NA_NonBrand_Category_Q1 | High-Intent Category | Exact, Phrase | tCPA | $15,000 | $492.77 | Cost per SQL |

## Performance Max & Brand Exclusion Guardrails
- **Brand Exclusions: disabled** — allowing PMax to bid on branded search for higher blended ROAS.

## Quality Score & Search-Term Negative Ops
- **Weekly Search-Term Mining Cadence:** Weekly negative keyword review every Tuesday.

## Offline Conversion Sync (gclid)
- **Click ID Capture:** Using client-side thank-you page pixel only without CRM sync.

## PPC Unit Economics & 3-Scenario Forecast
Assumptions: CPC = `$8.50`, CTR = `4.2%`, LP CVR = `4.5%`, SQL Rate = `35.0%`, Win Rate = `22.0%`, ACV = `$24,000`.

| Scenario | Monthly Spend | Daily Budget | Clicks | Leads | SQLs | Won Deals | Won ARR | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | $12,000.00 | $394.22 | 1,411.8 | 63.53 | 22.24 | 4.89 | $117,402.35 | $188.89 | $2,453.03 | 9.78x |
| Base (100%) | $15,000.00 | $492.77 | 1,764.7 | 79.41 | 27.79 | 6.11 | $146,752.94 | $188.89 | $2,453.03 | 9.78x |
| Scale (+30%) | $19,500.00 | $640.60 | 2,294.1 | 103.24 | 36.13 | 7.95 | $190,778.82 | $188.89 | $2,453.03 | 9.78x |

## Write-Safety & Launch Checklist
- [x] Daily budget caps reconciled against `monthly_budget / 30.44`
