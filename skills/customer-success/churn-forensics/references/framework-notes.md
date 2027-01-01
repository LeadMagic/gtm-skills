# Churn Forensics — Framework & Analytical Standards

## 1. Revenue Bridge & Retention Formulas

New-logo ARR is **strictly excluded** from retention bridges.

```text
Ending ARR = Beginning ARR + Expansion ARR - Contraction ARR - Churned ARR
GRR (%)    = ((Beginning ARR - Contraction ARR - Churned ARR) / Beginning ARR) * 100
NRR (%)    = (Ending ARR / Beginning ARR) * 100
Logo Ret % = ((Starting Logos - Churned Logos) / Starting Logos) * 100
```

## 2. Normalizing Vague "Budget" Churn Reasons

"Budget" is a symptom, not a root cause. Reclassify based on pre-churn telemetry:

| Raw CRM Reason | Pre-Churn Telemetry Signal | Normalized Root Cause | Avoidable? |
| :--- | :--- | :--- | :--- |
| `Budget` | Usage < 20% of licensed seats | `Value Gap / Low Adoption` | Yes |
| `Budget` | Never completed onboarding milestone | `Poor Onboarding` | Yes |
| `Budget` | Confirmed layoffs > 20% or bankruptcy | `Macro / Downsizing` | No |
| `Budget` | Missing core workflow requested in CS notes | `Product Gap` | Yes |
| `No Longer Needed` | Champion left < 60 days prior | `Champion Departed` | Yes |
| `Bad Fit` | Discount > 30% or non-ICP industry | `Bad-Fit ICP Sale` | Yes |
| `Payment Failed` | Dunning exhausted without card update | `Involuntary Payment Failure` | Yes |

## 3. Cohort Segmentation Dimensions

Always slice churned ARR across five structural dimensions to isolate systemic leaks:
1. **Acquisition Channel**: Inbound vs. Outbound vs. Partner
2. **Sales Rep / Pod**: Identifies over-promising or bad-fit discounting
3. **Discount Band**: `0-10%`, `11-25%`, `>25%` (high discounts often correlate with 2x churn)
4. **Onboarding Cohort**: Quarter/month of go-live and onboarding completion status
5. **Contract Term**: Monthly vs. Annual vs. Multi-Year

## 4. Win-Back Eligibility Rubric

| Tier | Criteria | Timing | Play |
| :--- | :--- | :--- | :--- |
| **Tier 1 (High Priority)** | `Champion Departed` or `Product Gap` (now resolved), prior usage >= 50% | 60–90 days post-churn | Executive outreach + feature proof |
| **Tier 2 (Nurture)** | `Macro / Downsizing` with positive NPS/CSAT | 6 months post-churn | Automated product updates + QBR invite |
| **Do Not Pursue** | `Bad-Fit ICP Sale` or `Out of Business` | Never | Exclude from outbound & win-back |
