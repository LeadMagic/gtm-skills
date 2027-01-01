# Incrementality & MMM Plan: [Company or Brand]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Measurement Horizon:** [e.g., 104 weeks historical MMM + 6-week Q2 Geo-Holdout]

## Geo-Holdout Experiment Specification

- **Target Channel & Hypothesis:** [Channel under test and expected incremental lift]
- **Test / Control Market Split:** [List test DMAs vs. matched synthetic-control DMAs and % spend]
- **Power, MDE & Confidence:** [e.g., 80% statistical power, 10% MDE, 90% confidence level]
- **Experiment Duration & Cooldown:** [e.g., 4 weeks active holdout + 2 weeks carryover cooldown]
- **Primary Decision Metric:** [Incremental conversions / iCAC / incremental pipeline]

## MMM Input Schema Specification

| Field Name | Grain | Category | Source System | Notes / Transformations |
|---|---|---|---|---|
| `week_start` | Weekly | Time Index | Warehouse | [Monday-aligned ISO week] |
| `incremental_conversions` | Weekly | Target KPI | CRM / Product DB | [Net-new qualified signups or revenue] |
| `channel_spend_usd` | Weekly x Channel | Media Input | Ad Platforms / ERP | [Search, Social, CTV, Display] |
| `channel_impressions` | Weekly x Channel | Media Exposure | Ad Platforms | [Used for adstock & saturation] |
| `seasonality_holiday_flag` | Weekly | Control Variable | Calendar / Macro | [Q4 spikes, holidays, promo flags] |

## Saturation & Marginal-ROI Findings

- **Saturated Channels (Low Marginal ROI):** [Channels operating on the flat tail of the Hill curve]
- **Under-Funded Channels (High Marginal ROI):** [Channels with steep marginal return at current spend]
- **Adstock / Lag Observations:** [Channels with 2-4 week carryover effects]

## Budget Reallocation Table

| Channel | Current Weekly Spend | Marginal ROI / iCAC | Proposed Weekly Spend | Change (%) | Min/Max Spend Cap |
|---|---|---|---|---|---|
| [Paid Search] | [$12,500] | [0.9x marginal] | [$9,500] | [-24%] | [+/-25% cap] |
| [Paid Social] | [$10,000] | [1.6x marginal] | [$10,500] | [+5%] | [+/-25% cap] |
| [YouTube / CTV] | [$6,000] | [2.3x marginal] | [$7,500] | [+25%] | [+/-25% cap] |

## Quality Check

- [ ] Geo-holdout spec defines test/control split, MDE/power, and duration
- [ ] MMM input schema covers KPI, spend, impressions, and non-media control variables
- [ ] Saturation findings separate average ROI from marginal ROI
- [ ] Budget reallocation enforces explicit min/max spend caps
