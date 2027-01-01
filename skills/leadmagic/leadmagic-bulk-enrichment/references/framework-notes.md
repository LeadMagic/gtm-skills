# LeadMagic Bulk Enrichment — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of DAMA-DMBOK data quality management, CSV batching standards, and CRM import hygiene.

## 1. Pre-Upload CSV Hygiene & Deduplication

Never upload raw scraped exports into bulk enrichment without cleaning first:

| Check | Standard Rule | Credit Savings / Risk Prevented |
|---|---|---|
| **Required Columns** | `first_name`, `last_name`, `company_domain` (preferred over `company_name`), `linkedin_url` (if available) | Improves match rate by `15%–25%` |
| **Deduplication** | Dedupe on `(normalized_domain + normalized_email_or_linkedin)` | Eliminates duplicate credit burn |
| **Suppression Pre-Filter** | Remove existing customers, open opps, competitors, and DNC/unsubscribes **before** upload | Prevents wasted spend and compliance violations |
| **Batch Sizing** | Chunk very large files into `5,000 – 10,000` row batches with stable `external_row_id` | Enables clean partial-retry recovery |

## 2. Validation Status Routing (Never Collapse Statuses)

Treat LeadMagic validation states as distinct operational tiers:

| Status | Outbound / CRM Routing |
|---|---|
| `valid` | Safe for primary outbound sequencer & CRM sync |
| `catch_all` / `accept_all` | Isolate from primary domain pools; test only via throttled secondary domains if needed |
| `invalid` / `disposable` | Hard block—never push to any email sequencer |
| `not_found` / `unknown` | Route to fallback waterfall or LinkedIn/phone channel |

## 3. Idempotent CRM Export Rules

Map exports using `crm_record_id` or `email` upsert keys, stamp `enrichment_source = leadmagic` + `enrichment_date`, and lock human-verified AE fields from bulk overwrites.

## Operational Audit & Execution Checklist (`leadmagic-bulk-enrichment`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to DAMA-DMBOK Data Quality Management, CSV Batching Best Practices, Data Quality Management rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (Required columns:; Optional columns:; Suppression rules:) and hands off cleanly to `leadmagic-cli, leadmagic-integrations, api-enrichment, waterfall-enrichment` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
