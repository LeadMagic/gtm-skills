# Reverse-ETL Activation — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented operational analytics and Reverse-ETL methodologies. Author and vendor names are cited solely for educational reference.

## 1. Benn Stancil — Modern Data Stack & Operational Analytics

**Core Premise:** Business logic (e.g., what qualifies as a Product-Qualified Account) should be defined once in SQL inside the cloud data warehouse, version-controlled, and tested—never duplicated across CRM workflows and ad-hoc scripts.

### Pre-Sync Warehouse Contract
1. **Materialize an Activation Mart:** Build a dedicated `mart_reverse_etl_*` table with one row per target CRM entity.
2. **Gate with Data Tests:** Run `unique` and `not_null` tests on the sync key plus range checks (e.g., `pqa_score BETWEEN 0 AND 100`) so broken upstream ETL jobs pause the sync instead of corrupting CRM records.

## 2. Hightouch & Census — Composable CDP & Reverse-ETL Playbooks

**Core Premise:** Reliable warehouse-to-CRM activation depends on diff-only state management, deterministic keys, and explicit write modes.

### Sync Mode & Key Selection
| Mode | Behavior | Safe When | Risky When |
|---|---|---|---|
| `Update-Only` | Updates existing CRM records; skips unmatched rows | Enriching rep-owned Accounts/Opps | Net-new PLG signups need creation |
| `Upsert` | Updates match or inserts new record | Deterministic `email` or `canonical_domain` key | Key is fuzzy (company name) |
| `Insert-Only` | Appends immutable activity/event logs | Creating `Task` or `Usage_Alert__c` records | Re-running without idempotency key |

### Rate-Limit & Batching Reference
- **Salesforce:** Use Bulk API 2.0 for >2,000 changed records; keep REST batch size <=200 and respect daily 24h API call allocation.
- **HubSpot:** Batch endpoints up to 100 records/call; throttle to stay under 100–150 requests per 10 seconds.
- **Attio:** Use `assert` (upsert by matching attribute) and respect workspace rate limits with exponential backoff + jitter on HTTP `429`.

## 3. Scott Brinker — Composable MarTech Architecture

**Core Premise:** Keep the warehouse as the system of record for behavioral and billing telemetry, and treat CRM/sequencers as thin execution surfaces that subscribe only to the fields needed for routing and personalization.

## 4. Worked Hypothetical Example

Suppose **MetricFlow** (`example.com`) syncs `mart_gtm.pqa_activation` from Snowflake to HubSpot every 15 minutes:
- **Sync Key:** `hubspot_company_id` (primary) or `canonical_domain` (upsert fallback).
- **Mapped Fields:** `pqa_score` (`Number`), `active_seats_7d` (`Number`), `pqa_trigger_reason` (`String`), `last_product_activity_at` (`Datetime`).
- **Safety:** `Update-Only` for `Account_Owner` protection; diff-only sync reduces daily API calls from 90,000 to 1,400.
- **Dead-Letter Runbook:** Rows rejected for invalid domain format route to `ops.retl_dead_letter` and trigger `#revops-alerts` in Slack if >2% of a batch fails.
