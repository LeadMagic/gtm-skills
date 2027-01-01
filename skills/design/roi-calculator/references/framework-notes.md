# ROI Calculator — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Madhavan Ramanujam's *Monetizing Innovation*, ValueSelling Framework, David Skok's SaaS Unit Economics, MEDDICC Economic Buyer Metrics, and Gartner TCO/ROI methodology.

## 1. Evidence Hierarchy (Gold / Silver / Bronze / Copper)

CFOs reject ROI models built on vendor-invented percentages. Tag every input assumption with its evidence tier:

| Tier | Source Type | Credibility with CFO | Haircut Applied |
|---|---|---|---|
| **Gold** | Customer's own P&L, ERP, or discovery-validated baseline | `Highest` | `0%` (use customer's exact figure) |
| **Silver** | Verified peer case study from same industry/headcount | `High` | `15% – 25%` conservative discount |
| **Bronze** | Third-party analyst benchmark (Gartner, KeyBanc, SaaS Capital) | `Moderate` | `25% – 35%` conservative discount |
| **Copper** | Internal vendor estimate / unvalidated assumption | `Low` | `50%` haircut + flag for validation |

## 2. Mandatory 3-Scenario Sensitivity & Financial Math

Never present a single aggressive ROI number. Model **Conservative / Base / Best** across a **3-year horizon** with explicit Year-1 ramp and discount rate (\(r = 8\%–12\%\)):

\[
\text{NPV} = -C_0 + \sum_{t=1}^{3} \frac{\text{Benefit}_t - \text{Cost}_t}{(1 + r)^t}, \quad \text{3Y ROI (\%)} = \frac{\sum \text{Benefit} - \sum \text{Cost}}{\sum \text{Cost}} \times 100
\]

- **Payback Period Target:** Enterprise CFOs generally require `< 12 months` payback on the **Base** case and `< 18 months` on the **Conservative** case.
- **Zero/Negative Baseline Guardrail:** Refuse to compute ROI if baseline problem cost `<= $0` or sensitivity assumptions are missing.

## 3. MEDDICC & ValueSelling Co-Authoring Rule

An ROI calculator is a **co-authored champion tool**, not a closing ambush. Walk the Champion and Economic Buyer through the inputs live so they adjust and own the Conservative case before presenting to Finance.

## Operational Audit & Execution Checklist (`roi-calculator`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Madhavan Ramanujam** — Monetizing Innovation (WTP research); **ValueSelling Framework** — Value pyramid and quantified value; **David Skok — SaaS Unit Economics** — SaaS metrics — CAC payback, LTV/CAC, unit economics by stage.) and hands off cleanly to `deal-desk, pricing-strategy, saas-metrics-calculator, sales-enablement, demo-scripts` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
