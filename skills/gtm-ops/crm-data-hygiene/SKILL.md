---
name: crm-data-hygiene
description: >-
  Use when cleaning duplicate CRM records, standardizing picklists, or setting
  up field-level survivorship rules before enrichment or migration. Produces a
  six-dimension quality scorecard, deterministic and fuzzy dedupe rules,
  survivorship precedence matrix, normalization dictionary, and merge rollback log.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [crm-hygiene, deduplication, data-quality, survivorship, revops, governance]
  related_skills: [crm-lifecycle-architecture, data-enrichment-strategy, waterfall-enrichment, gtm-operations]
  frameworks:
    - "DAMA-DMBOK — Six Data Quality Dimensions"
    - "Jeff Ignacio — RevOps FAST Data Governance"
    - "Matthew Volm (RevOps Co-op) — CRM Hygiene & Deduplication Standards"
---

# CRM Data Hygiene

## Overview

Duplicate accounts, free-text job titles, and unstandardized country/industry fields break lead routing, skew territory capacity, and cause automated enrichment tools to overwrite rep-verified intelligence. Running a one-time bulk merge without survivorship rules or rollback snapshots often destroys historical activity and attribution.

This skill establishes a repeatable CRM data hygiene system: a six-dimension data quality baseline, deterministic and fuzzy deduplication rules, a field-level survivorship precedence matrix, picklist normalization dictionaries, and pre/post-merge rollback audit logs.

## When to Use

- User asks to "clean our CRM data", "deduplicate Salesforce/HubSpot accounts", or "define merge survivorship rules"
- Lead routing, territory assignment, or attribution reports are failing due to duplicate or malformed records
- User is preparing a CRM migration, Reverse-ETL launch, or bulk enrichment run
- User needs standardized picklist dictionaries for Country, Industry, Employee Band, or Persona/Title

Do NOT use for:
- Designing canonical CRM objects and revenue lifecycle stages — use `crm-lifecycle-architecture`
- Selecting enrichment vendors or building API waterfalls — use `waterfall-enrichment` or `data-enrichment-strategy`
- Syncing warehouse PQLs into CRM — use `reverse-etl-activation`

## Authoritative Foundations

- **DAMA-DMBOK — Six Data Quality Dimensions.** Evaluates CRM health across Completeness, Uniqueness, Consistency, Accuracy, Timeliness, and Validity with measurable % thresholds.
- **Jeff Ignacio — RevOps FAST Data Governance.** Structures data hygiene around Frictionless capture, Automated normalization, Standardized definitions, and Transparent ownership.
- **Matthew Volm (RevOps Co-op) — CRM Hygiene & Deduplication Standards.** Codifies deterministic vs. fuzzy match tiers, non-destructive merge order, and pre-merge backup snapshots.

## Step-by-Step Process

### Phase 1: Score the Six Data Quality Dimensions

Benchmark core CRM objects (`Account`, `Contact`, `Lead`, `Opportunity`) across DAMA-DMBOK's six dimensions: Completeness, Uniqueness, Consistency, Accuracy, Timeliness, and Validity.

### Phase 2: Define Deterministic & Fuzzy Deduplication Rules

1. **Deterministic (Auto-Merge Eligible):** Exact `lowercase(trim(email))` for Contacts/Leads; normalized `canonical_domain` (strip `www.`, protocol, path) for Accounts, excluding freemail domains (`gmail.com`, `yahoo.com`).
2. **Fuzzy (Human-Review Queue):** Normalized company name (strip `Inc.`, `LLC`, `Corp`, punctuation) + Billing Country/State, or Contact `First + Last Name` + `Account ID` with Jaro-Winkler/Levenshtein similarity >=0.90.

### Phase 3: Build the Field-Level Survivorship Precedence Matrix

Specify which source wins during a merge or enrichment write for every critical field (e.g., `Billing/ERP > Rep Verified > Enrichment Vendor > Web Form`), and require `Concatenate` or `Keep Earliest` for attribution timestamps (`First Touch UTM`, `Created Date`).

### Phase 4: Standardize Normalization Dictionaries & Guardrails

1. Lock canonical dictionaries for `Country` (ISO 3166-1 alpha-2), `Industry` (mapped to GTM ICP tiers), `Job Level / Persona`, and `Phone` (E.164).
2. Add **Automated Enrichment Guardrails** (never overwrite non-blank rep-locked fields; block freemail/disposable domains from creating corporate Accounts).
3. Require a **Pre/Post-Merge Backup & Rollback Audit Log** exporting `Survivor ID`, `Merged IDs`, `Timestamp`, and full field snapshot before any batch merge runs.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Six-Dimension Data Quality Baseline
2. Deterministic & Fuzzy Deduplication Rules
3. Field-Level Survivorship Precedence Matrix
4. Normalization & Picklist Dictionary
5. Enrichment Guardrails & Merge Rollback Audit Log
6. Quality Check

## Quality Check

- [ ] Baseline scorecard covers all 6 DAMA-DMBOK dimensions with current % and target %
- [ ] Deduplication rules separate deterministic auto-merge keys from fuzzy human-review keys
- [ ] Survivorship matrix defines winner rules for >=3 critical fields including timestamps
- [ ] Normalization dictionary maps raw values to canonical standards for >=3 field families
- [ ] Pre-merge backup, enrichment overwrite guardrails, and rollback audit log are specified

## Common Pitfalls

1. **Auto-merging fuzzy company-name matches.** Merges distinct subsidiaries or similarly named businesses (`Apex Cloud` vs. `Apex Cleaning`). *Fix:* Auto-merge only on deterministic `canonical_domain` or `email`; route fuzzy matches to a review queue.
2. **Overwriting `Created Date` or `First Touch` on merge.** Corrupts cohort and attribution reporting. *Fix:* Enforce `Keep Earliest` survivorship on all original-source and timestamp fields.
3. **Running bulk merges without a pre-merge snapshot.** *Fix:* Export full record JSON/CSV and log `Survivor_ID <- Merged_ID` before executing.

## Execution Artifacts

- `references/framework-notes.md` — Operational standards from DAMA-DMBOK, Jeff Ignacio, and RevOps Co-op
- `templates/output-template.md` — Structured data quality scorecard, dedupe, survivorship, and rollback template
- `scripts/check-output.py` — Validator enforcing 6 dimensions, deterministic+fuzzy rules, survivorship matrix, normalization dictionary, and rollback log

## Related Skills

- **crm-lifecycle-architecture**: Canonical CRM objects, lifecycle stages, and field ownership
- **data-enrichment-strategy**: Designing enrichment coverage and refresh cadences
- **waterfall-enrichment**: Multi-provider contact and company enrichment waterfalls
- **gtm-operations**: Broader RevOps cadence, routing, and governance
