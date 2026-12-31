# Renewal and NDR Management — Framework Notes

## 1. Dave Kellogg's ARR Bridge & Retention Math

Cohort retention must be calculated on the exact set of customers active at the start of the period (`Starting ARR`). Never include new-logo ARR acquired during the period.

- **Ending ARR** = `Starting ARR - Churn - Contraction + Expansion`
- **GRR (%)** = `((Starting ARR - Churn - Contraction) / Starting ARR) * 100` (bounded `[0%, 100%]`)
- **NDR (%)** = `((Starting ARR - Churn - Contraction + Expansion) / Starting ARR) * 100`

## 2. TSIA LAER & Gainsight Risk-Tier Routing

| Risk Tier | Signal Trigger | Escalation Owner | Mandatory Play |
|---|---|---|---|
| **Green** | Adoption >=80%, Champion active, ROI confirmed | CSM / AM | T-90 expansion + multi-year uplift proposal |
| **Yellow** | Champion turnover, usage drop >20%, open P1 ticket | CS Manager + AE | T-120 executive sponsor outreach + 30-day recovery plan |
| **Red** | Explicit non-renewal intent or competitor bake-off | VP CS + Executive Sponsor | Formal save plan, commercial restructure, bi-weekly exec sync |

## 3. Worked Hypothetical Cohort Example

*Note: All figures, dates, and company references below are hypothetical examples.*

- **Cohort:** Q4 Enterprise Renewals (hypothetical) | **Renewal Date:** `2026-12-31` | **Auto-Renewal Opt-Out Deadline:** `2026-11-01` (60-day notice window)
- **Starting ARR:** `$4,000,000`
- **Churn:** `$160,000`
- **Contraction:** `$120,000`
- **Expansion:** `$680,000` (existing cohort only; new-logo ARR = `$0`)
- **Ending ARR:** `$4,400,000`
- **GRR:** `((4,000,000 - 160,000 - 120,000) / 4,000,000) * 100 = 93.0%`
- **NDR:** `((4,000,000 - 160,000 - 120,000 + 680,000) / 4,000,000) * 100 = 110.0%`
