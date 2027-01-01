# CRM Integration — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Winning by Design Bowtie, HubSpot Lifecycle Model, Salesforce Object Architecture, and Attio Programmable CRM patterns.

## 1. Source-of-Truth & Field Ownership Matrix

Most CRM sync failures stem from bidirectional overwrites without field-level ownership. Define **one canonical writer** per field group:

| Field Group | System of Truth | Sync Direction | Overwrite Policy |
|---|---|---|---|
| **Contract ARR, Billing, Renewal Date** | Billing / ERP (Stripe / NetSuite) -> CRM | One-way into CRM | Automated; reps cannot edit ARR manually |
| **Deal Stage, Close Date, Next Step** | CRM (AE-owned) | CRM -> BI / Slack | Never overwritten by enrichment or marketing tools |
| **Lead Source / UTM / Attribution** | Marketing Automation / Warehouse -> CRM | Write-once (`First Touch`), append-only | Lock `Original Source` after first population |
| **Firmographics (Headcount, Industry)** | Enrichment Pipeline -> CRM | Fill-if-blank or `90`-day TTL | Respect `manual_override = true` flag |

## 2. Deduplication & Identity Keys

| Object | Primary Dedupe Key | Secondary Fallback | Merge Rule |
|---|---|---|---|
| **Company / Account** | Normalized root `domain` (strip `www.`, `https://`, paths) | Legal name + Country | Preserve oldest `Created Date` & all open Opportunities |
| **Contact / Person** | Lowercase trimmed `email` | LinkedIn profile URL | Merge activity history; retain active opt-out/DNC flags |

**Non-Negotiable:** Opt-out / `Do Not Contact` / `Unsubscribed` booleans must be **sticky** (`true` wins over `false` on every merge).

## 3. Winning by Design Bowtie Stage Gates

Enforce explicit **Exit Criteria** (not rep intuition) on every opportunity stage transition:
- **Stage 1 -> 2 (Discovery -> Qualified):** Pain + Impact + Timeline (`SPICED`) logged.
- **Stage 2 -> 3 (Qualified -> Evaluation):** Economic Buyer identified + Mutual Action Plan shared.
- **Stage 3 -> 4 (Evaluation -> Commit):** Technical/Security sign-off + commercial terms approved.
