# Waterfall Enrichment — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of DAMA-DMBOK data quality dimensions, Clay waterfall enrichment architecture, and Google/Yahoo 2024 bulk sender deliverability requirements.

## 1. Cost-Ordered Waterfall Sequencing

A waterfall queries providers sequentially from **lowest cost / highest accuracy** to **highest cost / broadest fallback**, stopping the moment a `valid` verified result is returned:

| Step | Action | Stop Condition | Target Cost / Row |
|---|---|---|---|
| **Step 0 — Hygiene** | Normalize domain, deduplicate, filter non-ICP rows | Drop non-ICP before spending credits | `$0.00` |
| **Step 1 — Primary Finder** | High-precision work email finder (e.g., LeadMagic) | Stop on `valid` SMTP/MX verified email | `$0.01 – $0.03` |
| **Step 2 — Fallback Finder** | Secondary email provider | Only runs if Step 1 returned `not_found` | `$0.02 – $0.05` |
| **Step 3 — Verification Gate** | Independent email validation prior to sequencer push | Block `invalid` & `disposable`; isolate `catch-all` | `$0.003 – $0.01` |

## 2. DAMA-DMBOK Data Quality Dimensions

Score every enrichment pipeline monthly across four measurable dimensions:
- **Completeness:** `%` of `Tier 1/2` ICP contacts with verified work email (benchmark target: `>= 75%`–`85%`).
- **Accuracy / Validity:** Hard-bounce rate on live sends (`< 1.5%` target; `>= 2.0%` triggers immediate sender pause).
- **Timeliness:** Median age of job-title verification (`<= 90 days` for active outbound).
- **Consistency:** Standardized job-level/department enums (`VP`, `Director`, `C-Level`) rather than raw unparsed titles.

## 3. Google & Yahoo 2024 Bulk Sender Guardrails

Google and Yahoo enforce strict spam-complaint (`< 0.3%` hard ceiling, `< 0.1%` target) and bounce thresholds. Never push unverified `catch-all` addresses into primary domain pools—route verified `valid` emails to primary campaigns and test `catch-all` addresses only on isolated, throttled validation domains if at all.
