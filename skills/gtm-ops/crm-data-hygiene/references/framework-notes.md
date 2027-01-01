# CRM Data Hygiene — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented data governance and RevOps methodologies. Frameworks and practitioners are cited solely for educational reference.

## 1. DAMA-DMBOK — Six Data Quality Dimensions

**Core Premise:** "Clean CRM data" is ambiguous unless measured across six distinct dimensions:
| Dimension | CRM Definition | Example Metric |
|---|---|---|
| **Completeness** | % of required ICP/routing fields populated | `% Accounts with canonical_domain & employee_band` |
| **Uniqueness** | % of records free of duplicate entities | `1 - (Duplicate Accounts / Total Accounts)` |
| **Consistency** | Alignment across CRM, billing, and warehouse | `% Accounts matching Stripe/NetSuite ARR` |
| **Accuracy** | Ground-truth correctness vs. real-world state | `Email bounce rate < 2%; verified active job titles` |
| **Timeliness** | Recency of enrichment and job-change updates | `% Key accounts refreshed within last 90 days` |
| **Validity** | Conformance to picklists, ISO codes, and regex | `% Countries in ISO-3166-1 alpha-2 format` |

## 2. Jeff Ignacio — RevOps FAST Data Governance

**Core Premise:** Governance fails when it relies on manual rep policing:
- **Frictionless Capture:** Minimize required form fields; enrich firmographics asynchronously.
- **Automated Normalization:** Normalize domains, phone numbers (E.164), and titles via workflow/warehouse rules on ingest.
- **Standardized Definitions:** One picklist dictionary shared by Marketing, Sales, and CS.
- **Transparent Ownership:** Every field has a single system or role owner.

## 3. Matthew Volm (RevOps Co-op) — CRM Hygiene & Deduplication Standards

**Core Premise:** Deduplication must protect revenue attribution and support full rollback.

### Match Tier & Survivorship Pattern
- **Tier 1 (Deterministic Auto-Merge):** `lowercase(email)` for Contacts; `canonical_domain` (excluding `gmail.com`, `outlook.com`, etc.) for Accounts.
- **Tier 2 (Fuzzy Review Queue):** Normalized company name + Country/State (`similarity >= 0.90`).
- **Survivorship Rules:**
  - `Account Owner`: Keep record with open Opportunity > most recent activity > earliest owner.
  - `First Touch UTM / Created Date`: Keep earliest non-null value.
  - `Industry / Employee Count`: Billing/Rep-Verified > Enrichment Vendor > Self-Reported Form.

## 4. Worked Hypothetical Example

Suppose **GridScale** (`example.com`) audits 42,000 Salesforce Accounts before launching territory carving:
- **Baseline:** Uniqueness is 86% (5,880 duplicate domains from `www.` vs. bare domain and `Inc.` variations); Country Validity is 71% (`US`, `USA`, `United States`).
- **Execution:** Export pre-merge snapshot (`s3://revops-backups/merge-2026-01/`), auto-merge 4,100 deterministic domain duplicates keeping earliest `CreatedDate` and open-opp `OwnerId`, route 1,780 fuzzy matches to weekly RevOps review, and normalize Country to ISO alpha-2.
- **Result:** Uniqueness rises to 98.4% and routing SLA failures drop by 64%.
