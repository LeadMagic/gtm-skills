---
name: reverse-etl-activation
description: >-
  Use when syncing warehouse-computed PQLs, PQAs, usage thresholds, or
  churn-risk scores from Snowflake, BigQuery, or Postgres into Salesforce,
  HubSpot, or Attio. Produces a source-to-CRM field mapping, deterministic sync
  keys, dedupe/rate-limit rules, and a failure/dead-letter runbook.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: automation
  tags: [reverse-etl, operational-analytics, pql, pqa, crm-sync, warehouse]
  related_skills: [crm-integration, salesforce-setup, hubspot-setup, attio-setup, signal-scoring]
  frameworks:
    - "Benn Stancil — Modern Data Stack & Operational Analytics"
    - "Hightouch & Census — Composable CDP & Reverse-ETL Playbooks"
    - "Scott Brinker — Composable MarTech Architecture"
---

# Reverse-ETL Activation

## Overview

Point-to-point webhooks and fragile Zapier chains break when GTM teams need warehouse-computed metrics—like 7-day rolling active seats, PQL/PQA scores, or expansion thresholds—synced reliably into CRM objects. Uncontrolled syncs also overwrite rep-entered fields, create duplicate accounts, and exhaust Salesforce or HubSpot API quotas.

This skill designs a production Reverse-ETL activation pipeline from Snowflake, BigQuery, or Postgres into Salesforce, HubSpot, or Attio with deterministic sync keys, diff-only upserts, API rate-limit protection, and dead-letter alerting.

## When to Use

- User asks to "sync warehouse PQLs to Salesforce/HubSpot/Attio" or "design a Reverse-ETL pipeline"
- User needs deterministic upsert keys and field-ownership rules before connecting Hightouch, Census, or custom sync scripts
- User wants to push usage thresholds, churn-risk scores, or billing tiers from SQL models into CRM workflows
- User is hitting CRM API rate limits or duplicate records from noisy event-level syncs

Do NOT use for:
- General webhook/iPaaS orchestration without a warehouse source — use `crm-integration` or `n8n-automation`
- Cleaning existing CRM duplicates and picklists — use `crm-data-hygiene`
- Designing multi-source enrichment waterfalls — use `waterfall-enrichment`

## Authoritative Foundations

- **Benn Stancil — Modern Data Stack & Operational Analytics.** Separates analytical warehouse modeling (SQL transformations, dbt tests) from operational activation so business definitions live in one governed warehouse layer rather than inside CRM formulas.
- **Hightouch & Census — Composable CDP & Reverse-ETL Playbooks.** Establishes diff-based syncs (only send changed rows), deterministic external IDs, `upsert` vs. `update-only` modes, and dead-letter queue inspection for failed CRM writes.
- **Scott Brinker — Composable MarTech Architecture.** Positions the cloud data warehouse as the shared system of intelligence feeding CRM, marketing automation, and CS tools without duplicating customer state in proprietary silos.

## Step-by-Step Process

### Phase 1: Define Warehouse Source Models & Activation Signals

1. Point every sync at a **governed warehouse table/view** (e.g., `mart_gtm.account_pqa_signals`), never raw event logs.
2. Require a `dbt` / SQL uniqueness and non-null test on the primary key before any sync runs.
3. Classify each signal by action type: **PQL/PQA routing**, **Usage threshold alert**, or **Churn/Expansion health score**.

### Phase 2: Map Source Columns to CRM Objects & Fields

1. Map each warehouse column to its exact CRM object (`Account`/`Company`, `Contact`/`Person`, `Opportunity`/`Deal`) and API field name.
2. Specify **Write Mode** (`Update-Only` vs. `Upsert` vs. `Insert-Only`) and **Field Precedence** so Reverse-ETL never overwrites human-owned fields (`Account Owner`, `Stage`, `Next Step`).

### Phase 3: Lock Sync Keys, Dedupe & Rate-Limit Rules

1. Choose a **deterministic sync key**: `crm_account_id` first, falling back to normalized `canonical_domain` (for Accounts) or `lowercase(email)` (for Contacts) only when `Upsert` is explicitly approved.
2. Enable **diff-only syncing** (hash/timestamp comparison) and batching (e.g., Bulk API 2.0 for >2,000 rows in Salesforce; batch size 100 for HubSpot; <=25 req/sec throttle for Attio) with exponential backoff on HTTP `429`.

### Phase 4: Build Failure Alerting & Dead-Letter Runbook

1. Route row-level rejections (`VALIDATION_ERROR`, `REQUIRED_FIELD_MISSING`, `UNABLE_TO_LOCK_ROW`) to a warehouse dead-letter table or Slack/PagerDuty alert.
2. Set explicit SLAs: alert when failure rate >2% or sync lag exceeds 2x cadence, with clear replay steps after schema fixes.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Warehouse Source Models & Activation Signals
2. Source-to-CRM Object & Field Mapping Table
3. Sync Key, Upsert & Dedupe Safety Rules
4. Sync Cadence, Trigger & Rate-Limit Governance
5. Failure Alerting & Dead-Letter Runbook
6. Quality Check

## Quality Check

- [ ] Source model includes primary-key uniqueness/not-null gate before sync execution
- [ ] Field mapping table covers >=4 fields with CRM API names, types, and write modes
- [ ] Sync key and upsert/dedupe rules prevent duplicate records and rep-field overwrites
- [ ] Sync cadence and API rate-limit/batching controls match the target CRM
- [ ] Failure alerting and dead-letter replay steps include numeric thresholds and owners

## Common Pitfalls

1. **Syncing raw event streams instead of aggregated warehouse models.** Burns CRM API quotas on every pageview. *Fix:* Aggregate to daily/hourly account- or user-grain SQL marts and sync diffs only.
2. **Using `Upsert` on non-unique names.** Creates duplicate accounts when `ACME Corp` vs `Acme, Inc.` differ. *Fix:* Match on `crm_id` or `canonical_domain` / `email` only, or use `Update-Only` for non-sales-created leads.
3. **Silent row failures.** Validation rules in Salesforce silently drop 15% of PQLs. *Fix:* Monitor dead-letter rejection logs and alert on >2% row failure.

## Execution Artifacts

- `references/framework-notes.md` — Operational patterns from Benn Stancil, Hightouch/Census, and Scott Brinker
- `templates/output-template.md` — Reverse-ETL mapping, sync-safety, and dead-letter runbook template
- `scripts/check-output.py` — Validator enforcing mapping rows, sync keys/upsert safety, rate limits, and failure runbook

## Related Skills

- **crm-integration**: Event-driven webhook and iPaaS sync patterns
- **salesforce-setup**: Salesforce object, Bulk API, and validation rule configuration
- **hubspot-setup**: HubSpot object, property, and workflow configuration
- **attio-setup**: Attio object, attribute, and list setup
- **signal-scoring**: Designing the PQL/PQA scoring logic computed in the warehouse
