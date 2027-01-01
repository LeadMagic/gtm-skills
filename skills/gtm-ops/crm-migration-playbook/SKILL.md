---
name: crm-migration-playbook
description: >-
  Use when migrating B2B CRM data between HubSpot, Salesforce, or Attio,
  consolidating multi-instance CRMs after M&A, or rebuilding a schema without
  losing pipeline history. Produces a field-mapping spec, ID crosswalk, T-14
  to T+7 cutover runbook, reconciliation checks, and rollback triggers.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [crm-migration, hubspot, salesforce, attio, revops, data-migration, cutover]
  related_skills: [crm-integration, hubspot-setup, salesforce-setup, attio-setup, gtm-system-architecture]
  frameworks:
    - "Matthew Volm / RevOps Co-op — CRM Migration & Cutover Checklists"
    - "Jeff Ignacio — RevOps Systems Governance & Data Stewardship"
    - "Salesforce Ben / HubSpot Partner — CRM Cutover & Reconciliation Methodology"
---

# CRM Migration Playbook

## Overview

CRM migrations fail in predictable ways: teams export dirty duplicates, drop legacy record IDs so historical emails and activities detach from deals, or flip the DNS/API switch without numeric reconciliation. Recovering orphaned opportunity history after go-live costs weeks of manual cleanup and destroys rep trust in forecast numbers.

This skill produces an execution-ready bidirectional B2B CRM migration runbook (HubSpot ↔ Salesforce ↔ Attio) covering a pre-migration dedupe gate, object and picklist field mapping, legacy ID crosswalk and activity association preservation, a T-14 to T+7 freeze and cutover timeline, post-migration row-count and pipeline-sum reconciliation, and explicit rollback triggers.

## When to Use

- Migrating between HubSpot, Salesforce, and Attio (either direction)
- Consolidating two CRM instances after an acquisition or regional roll-up
- Rebuilding a polluted CRM schema into a clean target instance
- Auditing an in-flight migration that lacks reconciliation or rollback gates

Do NOT use for:
- Ongoing day-to-day webhook or iPaaS sync between two live systems — use `crm-integration`
- Initial single-CRM setup from scratch with no legacy data — use `salesforce-setup`, `hubspot-setup`, or `attio-setup`

## Authoritative Foundations

- **Matthew Volm / RevOps Co-op — CRM Migration & Cutover Checklists.** Treats CRM migration as a staged systems cutover: lock schema changes early, run a full sandbox dress rehearsal with production-volume data, enforce a strict write-freeze window, and verify record parity before unlocking rep access.
- **Jeff Ignacio — RevOps Systems Governance & Data Stewardship.** Establishes canonical object ownership, picklist standardization, and pre-migration hygiene gates so legacy technical debt (stale stages, unmapped lead sources, orphan contacts) is resolved before import rather than replicated.
- **Salesforce Ben / HubSpot Partner — CRM Cutover & Reconciliation Methodology.** Preserves relational integrity across Accounts, Contacts, Deals, and Engagements via an immutable `legacy_crm_id` external ID on every object, loaded in parent-before-child order, and audited via SQL/report parity checks.

## Step-by-Step Process

### Phase 1: Pre-Migration Audit & Dedupe Gate
1. **Inventory & Volume Baseline:** Export exact row counts by object (`Accounts/Companies`, `Contacts/People`, `Opportunities/Deals`, `Activities/Notes/Emails`) and sum open + closed-won ARR/pipeline in the source CRM.
2. **Dedupe & Archive Gate:** Merge duplicate accounts by normalized domain and contacts by email before extraction. Archive dead/unqualified records older than your retention threshold (e.g., >36 months inactive with zero deals) rather than polluting the target CRM.
3. **Integration & Automation Freeze:** Inventory every connected tool (MAP, sequencer, billing, enrichment, Slack alerts) and assign each a cutover action: `Pause`, `Re-point`, or `Retire`.

### Phase 2: Object, Picklist & Field Mapping
1. **Object Translation:** Map source objects to target objects (e.g., Salesforce `Account` + `Opportunity` ↔ HubSpot `Company` + `Deal` ↔ Attio `Company` + `Deal` list entry).
2. **Field & Picklist Mapping Table:** For every retained field, specify `Source Object.Field`, `Target Object.Field`, `Data Type`, `Transformation / Picklist Map`, and `Drop/Migrate` decision. Never migrate unused custom fields (<5% populated).

### Phase 3: Legacy ID Crosswalk & Association Preservation
1. **External ID Columns:** Create an indexed `legacy_crm_id` (and `legacy_source_system`) property on every target object before loading.
2. **Parent-First Load Order:** Load in strict dependency order: `Users/Owners` → `Companies/Accounts` → `Contacts/People` → `Deals/Opportunities` → `Line Items` → `Engagements (Emails, Calls, Notes, Tasks)`.
3. **Association Verification:** Validate that multi-object associations (e.g., Contact-to-Deal roles, Account hierarchies, email threads) resolve via the crosswalk table without creating orphan records.

### Phase 4: T-14 to T+7 Freeze, Cutover & Rollback Plan
1. **T-14 to T-2 (Sandbox Dress Rehearsal):** Execute full ETL into target sandbox, run reconciliation, and conduct 10-rep UAT on live deal workflows.
2. **T-1 to T+0 (Write Freeze & Cutover):** Announce read-only freeze in source CRM, run final delta extract, load target CRM, re-point integrations, and run reconciliation before lifting freeze.
3. **Rollback Triggers:** Define explicit numeric thresholds (e.g., >0.5% pipeline dollar variance, >1% missing open deals, broken SSO/routing after 2 hours) and exact steps to revert DNS/integrations to source CRM.

### Phase 5: Post-Migration Reconciliation & T+7 Stabilization
Compare source vs. target record counts, open pipeline sum by stage, closed-won ARR by quarter, and owner distribution. Hold daily T+1 to T+7 triage office hours for rep-reported edge cases.

## Output Format

Deliver a complete markdown runbook matching `templates/output-template.md`:
1. Migration Scope & Source Baseline
2. Pre-Migration Dedupe & Integration Freeze Gate
3. Source-to-Target Object & Field Mapping Table
4. Legacy ID Crosswalk & Association Load Order
5. T-14 to T+7 Cutover Timeline
6. Post-Migration Reconciliation Checks
7. Rollback Triggers & Reversion Protocol
8. Quality Check

## Quality Check

- [ ] Source baseline records exact object counts and total open/closed-won pipeline dollars
- [ ] Field mapping table covers Accounts, Contacts, Deals, and Activities with explicit transformations
- [ ] `legacy_crm_id` crosswalk and parent-before-child load order preserve all deal/activity associations
- [ ] Cutover schedule spans T-14 through T+7 with named owners and write-freeze window
- [ ] Reconciliation checks verify both record-count parity and pipeline dollar parity
- [ ] Rollback triggers specify quantitative failure thresholds and concrete reversion steps

## Common Pitfalls

1. **Migrating dirty data "to clean it up later."** Dirty picklists and duplicate domains break routing and reporting on day one in the new CRM. *Fix:* Enforce a hard dedupe and field-deprecation gate before extraction.
2. **Dropping `legacy_crm_id` after import.** Without the original primary key stored on target records, delta loads duplicate records and historical email/call threads cannot be re-attached. *Fix:* Store `legacy_crm_id` as a unique external ID on every object.
3. **Skipping a full-volume sandbox dress rehearsal.** Testing with 50 sample rows hides API rate limits, picklist truncation, and timeout failures. *Fix:* Run at least one full-volume rehearsal at T-7.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of RevOps Co-op cutover checklists, Ignacio systems governance, and Salesforce/HubSpot/Attio ID crosswalk patterns
- `templates/output-template.md` — Structured CRM migration runbook template with mapping, crosswalk, timeline, reconciliation, and rollback tables
- `scripts/check-output.py` — Executable validator enforcing field mapping, ID crosswalk, T-14 to T+7 schedule, numeric reconciliation checks, and rollback criteria

## Related Skills

- **crm-integration**: Ongoing bidirectional webhook and iPaaS sync after cutover
- **hubspot-setup**: Target HubSpot portal configuration and lifecycle stages
- **salesforce-setup**: Target Salesforce org objects, page layouts, and permission sets
- **attio-setup**: Target Attio workspace objects, lists, and attributes
- **gtm-system-architecture**: End-to-end GTM data model and system-of-record design
