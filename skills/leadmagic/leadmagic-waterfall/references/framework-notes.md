# LeadMagic Waterfall — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of LeadMagic email-finder/validation workflows, DAMA-DMBOK data quality dimensions, and Clay waterfall enrichment patterns.

## 1. Multi-Step Waterfall Order & Stop Logic

Order providers from **highest precision & lowest cost** to **broadest fallback**, halting immediately when a `valid` email is confirmed:

| Stage | Input Required | Execution Rule | Stop / Advance Condition |
|---|---|---|---|
| **1. Normalize & Dedupe** | `first_name`, `last_name`, `company_domain` | Strip `https://`, `www.`, paths; remove existing customers/DNC | Advance clean ICP rows only |
| **2. Primary Email Finder (LeadMagic)** | Name + `company_domain` (or LinkedIn URL) | Run `b2b_profile_to_work_email` / `find_work_email` | **Stop** if status == `valid` |
| **3. Secondary / Catch-All Fallback** | Unmatched rows from Stage 2 | Query secondary provider only for `not_found` rows | **Stop** if `valid` |
| **4. Independent Verification** | All candidate emails | Validate MX/SMTP status prior to sequencer sync | Block `invalid`/`disposable`; quarantine `catch_all` |

## 2. Target Waterfall Benchmarks

- **Combined Valid Match Rate:** `65% – 82%` on clean US/EU B2B SaaS ICP lists.
- **Production Hard-Bounce Ceiling:** `< 1.5%` (pause campaign immediately if bounce rate exceeds `2.5%`).
- **Credit Efficiency:** Waterfall short-circuiting typically cuts enrichment spend by `35% – 55%` compared to running all providers in parallel on every row.

## Operational Audit & Execution Checklist (`leadmagic-waterfall`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**LeadMagic docs — Email finder and validation** — Run find and validate as separate steps; only valid results should reach a sending tool.; **DAMA-DMBOK — Data quality dimensions** — Score each waterfall step on accuracy, completeness, validity, and timeliness, not coverage alone.; **Clay — Waterfall enrichment** — Query providers in sequence and stop at the first validated result to control cost.) and hands off cleanly to `clay-automation, email-finding, contact-verification, waterfall-enrichment` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
