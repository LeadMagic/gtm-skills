---
name: usage-based-ai-pricing
description: >-
  Use when designing AI usage-based, credit-based, or hybrid commit pricing,
  modeling LLM/inference unit-cost gross margins at P50/P95/P99, or planning a
  seat-to-usage migration. Produces a charge-metric matrix, credit conversion
  table, commit/overage rate card, gross-margin model, and migration guardrails.
  Triggers on: "AI pricing", "usage-based pricing", "credit model", "token
  margin", "commit and drawdown", "overage rate", "seat to usage migration".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: foundation
  tags: [pricing, ai-pricing, usage-based, credits, gross-margin, monetization]
  related_skills: [pricing-strategy, pricing-psychology, financial-modeling, deal-desk, plg-strategy]
  frameworks:
    - "Madhavan Ramanujam — Monetizing Innovation"
    - "Kyle Poyar — OpenView / Growth Unhinged State of Usage-Based Pricing"
    - "Patrick Campbell — ProfitWell Monetization Research"
    - "Metronome — Usage Metering, Commits & Credit Drawdown Patterns"
    - "Stripe Billing — Usage-Based Billing Meters & Entitlements"
---

# Usage-Based AI Pricing

## Overview

Traditional SaaS per-seat pricing breaks when AI agents perform the work of ten users while incurring variable inference, tool-call, and API costs on every run. This skill designs a defensible **Usage-Based & Hybrid AI Pricing Architecture** — selecting the right value metric, defining credit-to-unit conversions, structuring commit/drawdown/overage/rollover rules, stress-testing gross margin across P50/P95/P99 inference costs, and modeling seat-to-usage migration impact.

*Note: Pricing models and margin scenarios produced by this skill are strategic planning tools, not formal accounting, tax, or financial advice.*

## When to Use

- Pricing a new AI product, copilot, or autonomous agent workflow
- Converting raw tokens/API calls into buyer-legible credits or outcome units
- Designing enterprise annual commits with credit drawdown, overage rates, and rollover/expiry rules
- Stress-testing unit gross margin against P50, P95, and P99 inference cost tails
- Migrating existing seat-based customers to hybrid or consumption pricing without bill shock

Do not use for general SaaS packaging without variable AI unit costs — use `pricing-strategy`. Do not use for company-wide P&L statements — use `financial-modeling`.

## Authoritative Foundations

- **Madhavan Ramanujam — Monetizing Innovation** — Establishes willingness-to-pay discovery before architecture lock-in so the chosen charge metric scales with customer value rather than internal cost alone.
- **Kyle Poyar — OpenView / Growth Unhinged State of Usage-Based Pricing** — Benchmarks hybrid seat + commit + usage structures, showing how predictable base commits paired with overage meters protect net dollar retention.
- **Patrick Campbell — ProfitWell Monetization Research** — Demonstrates that value-metric alignment drives expansion revenue faster than packaging tweaks or discounting.
- **Metronome — Usage Metering, Commits & Credit Drawdown Patterns** — Codifies prepaid commit pools, credit burndown priority, overage rating, and rollover/expiry ledger rules.
- **Stripe Billing — Usage-Based Billing Meters & Entitlements** — Defines idempotent meter event aggregation, threshold alerts, and entitlement enforcement for production billing systems.

## Step-by-Step Process

### Phase 1: Select Charge Metric & Credit Conversion
Evaluate five candidate models (**Seat**, **Raw Consumption**, **Credit Pool**, **Outcome/Resolution**, **Hybrid Base + Usage**) across value alignment, buyer predictability, and margin protection. Define an explicit **Credit-to-Unit Conversion Table** (e.g., `1 credit = 1 workflow run` or `$0.05/credit`).

### Phase 2: Stress-Test Unit Cost & Gross Margin (P50 / P95 / P99)
Compute unit revenue (`Price per Unit`) against variable inference + tool-call cost at **P50**, **P95**, and **P99** scenarios:
- `Gross Margin % = ((Unit Price - Unit Cost) / Unit Price) * 100`
Verify that `Unit Price > P95 Unit Cost` (or flag an explicit `Margin Exception` with rate-limiting/caching mitigation).

### Phase 3: Lock Commit, Overage, Rollover & Migration Guardrails
Specify **Committed Spend ($)**, **Included Credits**, **Effective Credit Price**, **Overage Rate**, and **Rollover / Expiry Rule** (e.g., monthly reset vs 20% annual rollover cap). Build a **Seat-to-Usage Migration Guardrail Table** showing **Low**, **Median**, and **High** persona bill impacts (explicitly labeled as hypothetical examples) with cap/alert protections.

## Output Format

Deliver a structured Markdown pricing architecture matching `templates/output-template.md`:
- **Charge-Metric Decision Matrix:** Seat, Consumption, Credit, Outcome, Hybrid scored on predictability, value alignment, and margin safety.
- **Credit-to-Unit Conversion Table:** Action/unit, underlying compute/API driver, credits consumed, effective unit price.
- **Commit, Drawdown & Overage Rate Card:** Tier, Committed Spend, Included Credits, Effective Rate, Overage Rate, Rollover/Expiry Rule.
- **Unit-Cost Gross-Margin Model (P50/P95/P99):** Unit Price, Cost, Gross Margin % at P50, P95, and P99.
- **Seat-to-Usage Migration Guardrails (Hypothetical Examples):** Low, Median, and High usage personas with old vs new bill and guardrail cap.
- **Non-Accounting / Non-Financial-Advice Note:** Explicit planning disclaimer.

## Quality Check

- `Unit Price` exceeds `P95 Unit Cost` (or an explicit `Margin Exception` flag is documented).
- Stated Gross Margin % at P50, P95, and P99 matches `((Price - Cost) / Price) * 100` within `0.5` percentage points.
- `Committed Spend / Included Credits` reconciles with the stated effective credit rate, and Overage Rate + Rollover/Expiry rules are stated.
- Migration table includes `Low`, `Median`, and `High` personas explicitly labeled as hypothetical examples.
- Non-accounting / non-financial-advice note is present.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic checks pass.

## Common Pitfalls

- **Pricing on raw tokens for business buyers:** Buyers cannot budget around "1M output tokens"; abstract compute into workflow credits or outcomes.
- **Modeling margin only on P50 average cost:** Heavy agent loops at P95/P99 can turn "unlimited" tiers negative-margin overnight.
- **Silent overage shock:** Always pair usage meters with Stripe/Metronome 80%/100% threshold alerts and soft caps.
- **Unreconciled commit math:** Giving 120% bonus credits without updating the effective credit rate breaks overage anchoring.

## Execution Artifacts

- `references/framework-notes.md` — Ramanujam/Poyar/Metronome patterns, margin formulas, and worked hypothetical credit model.
- `templates/output-template.md` — Fillable Usage-Based AI Pricing template.
- `scripts/check-output.py` — Deterministic validator checking P50/P95/P99 margin math within 0.5pp, commit reconciliation, rollover rules, migration personas, and disclaimer.

## Related Skills

- `pricing-strategy` — Core B2B SaaS tiering, willingness-to-pay research, and packaging.
- `pricing-psychology` — Behavioral anchoring and framing for credit and hybrid rate cards.
- `financial-modeling` — Integrate AI COGS and usage expansion into company financial models.
- `deal-desk` — Govern custom enterprise commit discounts and overage waivers.
- `plg-strategy` — Design free credit allowances and self-serve upgrade triggers.
