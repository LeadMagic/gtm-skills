# Usage-Based AI Pricing Architecture: [Product / Tier — Hypothetical]

*(Disclaimer: This model is a strategic planning artifact and does not constitute accounting, tax, or financial advice.)*

## Charge-Metric Decision Matrix

| Model | Value Alignment | Buyer Predictability | Margin Protection | Fit Verdict |
|---|---|---|---|---|
| **Seat** | [Low / Med / High] | [High] | [Low for AI] | [Reject / Base only] |
| **Consumption (Raw)** | [Med] | [Low] | [High] | [Reject] |
| **Credit Pool** | [High] | [Med-High] | [High] | [Candidate] |
| **Outcome** | [Very High] | [Med] | [Med] | [Candidate] |
| **Hybrid (Base + Credits)** | [High] | [High] | [High] | [Selected] |

## Credit-to-Unit Conversion Table

| Action / Unit | Compute & API Driver | Credits Consumed | Effective Unit Price |
|---|---|---|---|
| [Action 1] | [TBD tokens / calls] | [TBD] | [$TBD] |
| [Action 2] | [TBD tokens / calls] | [TBD] | [$TBD] |

## Commit, Drawdown & Overage Rate Card

- **Tier Name:** [TBD]
- **Committed Spend:** [$TBD]
- **Included Credits:** [TBD]
- **Effective Credit Rate:** [$TBD] (`Committed Spend / Included Credits`)
- **Overage Rate:** [$TBD]
- **Rollover / Expiry Rule:** [TBD — e.g., unused credits expire at period end; max X% rollover on renewal]

## Unit-Cost Gross-Margin Model (P50 / P95 / P99)

*(All cost and margin figures below are hypothetical examples.)*

| Scenario | Unit Price ($) | Unit Cost ($) | Gross Margin (%) | Notes |
|---|---|---|---|---|
| **P50** | [$TBD] | [$TBD] | [TBD%] | Typical inference path |
| **P95** | [$TBD] | [$TBD] | [TBD%] | Long-context / retry path |
| **P99** | [$TBD] | [$TBD] | [TBD%] | Max-step ceiling |

## Seat-to-Usage Migration Guardrails (Hypothetical Examples)

| Persona | Usage Volume | Legacy Seat Bill | New Hybrid Bill | Delta & Guardrail Cap |
|---|---|---|---|---|
| **Low** | [TBD] | [$TBD] | [$TBD] | [TBD] |
| **Median** | [TBD] | [$TBD] | [$TBD] | [TBD] |
| **High** | [TBD] | [$TBD] | [$TBD] | [TBD] |
