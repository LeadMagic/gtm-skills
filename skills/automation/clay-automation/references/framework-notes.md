# Clay Automation — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of DAMA-DMBOK data quality, Ziellab 3-Waterfall Architecture, GTME Pulse templates, Eric Nowoslawski's Crawl-Walk-Run & GEX stack, and Jen Igartua's RevOps automation maturity model.

## 1. Jen Igartua — Data Before AI & Maturity Levels (0–4)

Never layer Claygent AI prompts on top of unverified or un-deduplicated company records:

| Maturity Level | Scope | Gate Before Advancing |
|---|---|---|
| **Level 0–1 (Manual / Basic)** | Clean CSV import + domain normalization + dedupe | `100%` unique `company_domain` keys |
| **Level 2 (Deterministic Waterfalls)** | Firmographic, email, and mobile waterfalls | Email bounce `< 2%` on test batch (`100` rows) |
| **Level 3 (AI Research / Claygent)** | Structured JSON extraction from pricing/careers/10-K | `>= 90%` schema parse rate on `25`-row sample |
| **Level 4 (Signal Loops & CRM Sync)** | Webhook-driven triggers + `clay_status` CRM push | Idempotent upsert verified in sandbox |

## 2. Ziellab 3-Waterfall Architecture & Credit Guardrails

Split enrichment into **three dedicated tables/waterfalls** rather than one bloated 80-column table:
1. **Company Qualification Table:** Enrich firmographics, headcount, and ICP score **first**. Drop `Skip` / non-ICP domains before spending a single people-enrichment credit.
2. **Contact Discovery & Work Email Waterfall:** Run LeadMagic -> fallback providers **only** on qualified `Tier 1/2` accounts. Require `valid` verification (never push `unknown`/`catch-all` without separate routing).
3. **Phone / Signal Table:** Run mobile lookup only for high-intent or Tier 1 outbound accounts.

## 3. CRM Push & `clay_status` Hygiene

- Every CRM push column must use **Lookup -> Update or Create** (upsert on `domain` or `email`)—never blind `Create` actions.
- Write a `clay_status` property (`Enriched`, `Skipped_Non_ICP`, `Validation_Failed`, `Pushed_2026_11`) back to the table and CRM for auditability.
- **Test-10 Rule (Eric Nowoslawski):** Always run new Claygent prompts and HTTP columns on `10` rows, inspect every cell, and fix JSON/rate-limit errors before running on `1,000+` rows.
