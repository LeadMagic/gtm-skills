# Reverse-ETL Activation Spec: [Company or Pipeline Name]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Source Warehouse:** [Snowflake / BigQuery / Postgres]
**Target CRM:** [Salesforce / HubSpot / Attio]

## Warehouse Source Models & Activation Signals

- **Source Model / View:** [`mart_gtm.account_pqa_signals`]
- **Pre-Sync Data Tests:** [Unique + not_null on primary key; freshness check <= 60 min]
- **Activation Signals Synced:** [PQL score, 7-day active users, usage threshold flags, churn-risk tier]

## Source-to-CRM Object & Field Mapping Table

| Warehouse Column | Data Type | Target CRM Object | CRM API Field Name | Write Mode | Overwrite Policy |
|---|---|---|---|---|---|
| [`canonical_domain`] | [STRING] | [Account / Company] | [`domain`] | [Upsert Key] | [Never overwrite if populated] |
| [`pqa_score`] | [INT] | [Account / Company] | [`pqa_score__c`] | [Upsert] | [Warehouse always wins] |
| [`active_seats_7d`] | [INT] | [Account / Company] | [`active_seats_7d__c`] | [Upsert] | [Warehouse always wins] |
| [`pql_trigger_reason`] | [STRING] | [Contact / Person] | [`pql_trigger_reason__c`] | [Update-Only] | [Warehouse always wins] |
| [`churn_risk_tier`] | [STRING] | [Account / Company] | [`churn_risk_tier__c`] | [Update-Only] | [Warehouse always wins] |

## Sync Key, Upsert & Dedupe Safety Rules

- **Primary Sync Key:** [CRM Record ID (`crm_account_id`) when present; fallback to normalized `canonical_domain` or `lowercase(email)`]
- **Dedupe & Collision Guardrail:** [Pre-aggregate to 1 row per key in SQL; reject/quarantine multi-match collisions]
- **Human-Owned Field Protection:** [Never map `Owner`, `Lifecycle Stage` (manual overrides), or `Deal Stage` into Reverse-ETL]

## Sync Cadence, Trigger & Rate-Limit Governance

- **Sync Cadence & Trigger:** [Every 15 minutes for PQL alerts; hourly/daily for health scores; diff-only change detection]
- **Batching & API Rate-Limit Handling:** [Batch size 100-200; Bulk API for >2,000 rows; exponential backoff on HTTP 429]
- **Concurrency Cap:** [Max 2 concurrent sync jobs against target CRM API]

## Failure Alerting & Dead-Letter Runbook

- **Alerting Channel & Threshold:** [Slack `#revops-alerts` + PagerDuty when row failure rate > 2% or sync lags > 2x cadence]
- **Dead-Letter Storage:** [Rejected rows + CRM error payloads written to `ops.retl_dead_letter_queue`]
- **Triage & Replay Procedure:** [Inspect error code (`VALIDATION_ERROR`, `LOCK_ROW`), fix upstream model or CRM rule, replay failed batch]

## Quality Check

- [ ] Warehouse source model enforces uniqueness and freshness tests prior to sync
- [ ] Mapping table defines >=4 fields with exact CRM API names and overwrite policies
- [ ] Primary sync key and dedupe rules prevent duplicate records and protect rep-owned fields
- [ ] Rate-limit batching, diff-only syncing, and dead-letter alerting thresholds are specified
