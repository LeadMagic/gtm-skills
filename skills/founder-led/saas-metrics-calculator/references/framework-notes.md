# SaaS Metrics Calculator — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of David Skok's SaaS Metrics 2.0, Jason Lemkin / David Sacks' Burn Multiple, Bessemer's Rule of 40, SaaS Capital, KeyBanc, and Meritech Capital benchmarks.

## 1. Canonical SaaS Formulas & Bridge Reconciliation

Every SaaS metrics report must reconcile the **Cohort ARR Bridge** before computing retention or unit-economics ratios:

\[
\text{Ending Retained ARR} = \text{Beginning ARR} + \text{Expansion ARR} - \text{Contraction ARR} - \text{Churned ARR}
\]

*(New-Logo ARR is reported separately and **excluded** from GRR and NRR.)*

| Metric | Exact Formula | Healthy Benchmark (`$1M–$10M ARR`) | Red Flag |
|---|---|---|---|
| **GRR (%)** | `(Begin - Con - Churn) / Begin × 100` | `88% – 94%` | `< 82%` (leaky bucket) |
| **NRR (%)** | `(Begin + Exp - Con - Churn) / Begin × 100` | `105% – 120%` | `< 95%` |
| **GM-Adjusted CAC Payback** | `S&M_(t-1) / (New MRR × GM%)` | `<= 12 – 15 months` | `> 20 months` |
| **LTV : CAC** | `(ACV × GM% / Annual Churn) / CAC` | `>= 3.0x – 5.0x` | `< 2.5x` |
| **Magic Number** | `(Net New ARR_q × 4) / S&M_(q-1)` | `>= 0.75 – 1.0+` | `< 0.5` |
| **Burn Multiple** | `Net Burn_q / Net New ARR_q` | `< 1.5x` | `> 2.5x` |

## 2. Anti-Patterns (Bad Math to Reject)

- **Blended NRR with New Logos:** Counting new-logo ARR inside NRR hides gross churn.
- **Unloaded CAC:** Dividing ad spend only by customers while omitting AE/SDR salaries, commissions, and GTM tools understates true CAC by `40%–65%`.
- **Gross-Revenue LTV:** Computing LTV without multiplying by `Gross Margin %` inflates LTV:CAC on services-heavy or AI-token-heavy products.

## Operational Audit & Execution Checklist (`saas-metrics-calculator`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**David Skok (forEntrepreneurs).** LTV:CAC, CAC payback, fully loaded S&M —; **Jason Lemkin / David Sacks.** Burn multiple = net burn ÷ net new ARR;; **Bessemer Cloud Atlas.** Rule of 40, stage benchmarks, PLG essays.) and hands off cleanly to `financial-modeling, gtm-metrics, pricing-strategy, churn-prevention, expansion-selling, board-meeting-prep, saas-outcomes, exiting-company` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
