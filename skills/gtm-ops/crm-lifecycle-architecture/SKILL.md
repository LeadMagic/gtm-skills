---
name: crm-lifecycle-architecture
description: >-
  Use when designing a platform-agnostic B2B CRM data model, canonical object
  ERD, or revenue lifecycle stage blueprint. Produces an Account/Contact/Deal/
  Buying-Committee schema, stage entry/exit SLAs, timestamp hygiene rules, and
  a cross-object field ownership matrix.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [crm-architecture, lifecycle-stages, bowtie-funnel, revops, data-model, slas]
  related_skills: [crm-data-hygiene, gtm-operations, revenue-capacity-planning, mql-nurture]
  frameworks:
    - "Jacco van der Kooij (Winning by Design) — Bowtie Revenue Architecture & GTM Data Model"
    - "Sangram Vajre (GTM Partners) — MOVE Framework"
    - "Forrester / SiriusDecisions — B2B Revenue Waterfall"
---

# CRM Lifecycle Architecture

## Overview

When Marketing, SDRs, AEs, and CS each define "MQL", "SQL", and "Account" differently inside the CRM, funnel conversion rates become unreadable, handoffs drop leads, and expansion deals get mixed into new-logo pipeline. Worse, overwriting stage timestamps makes it impossible to measure stage-to-stage velocity.

This skill defines a platform-agnostic B2B CRM data model and revenue lifecycle blueprint: canonical objects and relationships (`Account` hierarchy, `Contact`/`Lead`, `Opportunity`/`Deal`, `Buying Committee`), standardized lifecycle stages (`Subscriber -> MQL -> SAL -> SQL -> SQO -> Closed-Won -> Expansion`) with entry/exit criteria and SLAs, immutable timestamp hygiene, and cross-object field ownership.

## When to Use

- User asks to "design our CRM lifecycle stages", "build a CRM data model", or "standardize MQL to SQL handoffs"
- User is migrating CRMs (e.g., HubSpot -> Salesforce or Salesforce -> Attio) and needs a canonical ERD
- Conversion rates and sales velocity break because reps skip stages or overwrite timestamps
- User needs to separate New Logo, Renewal, and Expansion deal pipelines cleanly

Do NOT use for:
- Cleaning duplicate records and normalizing picklists — use `crm-data-hygiene`
- Writing nurture email copy for MQLs — use `mql-nurture`
- Building headcount and quota capacity models — use `revenue-capacity-planning`

## Authoritative Foundations

- **Jacco van der Kooij (Winning by Design) — Bowtie Revenue Architecture & GTM Data Model.** Models the full revenue lifecycle across acquisition (left side) and onboarding/retention/expansion (right side), requiring distinct deal types and stage timestamps at every conversion point.
- **Sangram Vajre (GTM Partners) — MOVE Framework.** Aligns lifecycle stages to buyer-verified progress and cross-functional GTM handoffs rather than internal activity checklists.
- **Forrester / SiriusDecisions — B2B Revenue Waterfall.** Establishes buying-group (multi-contact) attribution and explicit `MQL -> SAL -> SQL -> SQO` acceptance SLAs between Marketing and Sales.

## Step-by-Step Process

### Phase 1: Design the Canonical Object & Relationship Schema

Define the four core objects and their cardinality:
1. **Account (Parent/Child Hierarchy):** Ultimate Parent -> Subsidiary/Region Account (`canonical_domain`, `account_tier`).
2. **Contact / Person (Unified):** Single person record (avoiding Lead/Contact split where possible, or enforcing auto-conversion on Account match).
3. **Opportunity / Deal:** Explicitly typed (`New Business`, `Expansion`, `Renewal`) with `Amount` (ARR delta, never TCV mixed with ARR).
4. **Buying Committee / Contact Roles:** Junction object linking `Contact` <-> `Opportunity` with role (`Champion`, `Economic Buyer`, `Technical Evaluator`, `Blocker`).

### Phase 2: Define Revenue Lifecycle Stages, Criteria & SLAs

Lock entry criteria, exit criteria, owning team, and response SLA for every stage:
`Subscriber` -> `MQL` -> `SAL` (Sales Accepted) -> `SQL` (Discovery Qualified) -> `SQO` (Pipeline Opportunity) -> `Closed-Won` -> `Expansion` (plus `Disqualified` / `Nurture` recycle paths).

### Phase 3: Enforce Timestamp Hygiene & Velocity Rules

1. Stamp two immutable date/time fields per stage: `first_entered_<stage>_at` (set once, never overwritten) and `latest_entered_<stage>_at` (tracks recycled leads).
2. Enforce forward-progression rules or mandatory `Disqualification_Reason` so stage-to-stage conversion and cycle-time math never break.

### Phase 4: Publish Cross-Object Field Ownership Matrix

Assign every critical field a single **System/Team Owner** (`Marketing Automation`, `RevOps`, `AE`, `CS`, `Billing`) and explicitly list who has read-only vs. write access.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Canonical Object & Relationship Schema
2. Revenue Lifecycle Stage Definitions & SLAs
3. Timestamp Hygiene & Funnel Velocity Rules
4. Cross-Object Field Ownership Matrix
5. Quality Check

## Quality Check

- [ ] Object schema covers Account hierarchy, Contact/Lead, Opportunity/Deal types, and Buying Committee roles
- [ ] Lifecycle stage table defines >=6 stages with entry criteria, exit criteria, owner, and SLA
- [ ] Timestamp hygiene separates immutable `first_entered` from `latest_entered` fields
- [ ] Field ownership matrix assigns single owners across Marketing, Sales, CS, and Billing/RevOps

## Common Pitfalls

1. **Mixing New Logo, Renewal, and Expansion in one pipeline.** Inflates new-logo win rates and hides contraction. *Fix:* Require explicit `Deal Type` and separate ARR delta tracking.
2. **Overwriting `MQL_Date` when a lead recycles.** Destroys cohort velocity and SLA reporting. *Fix:* Keep `first_mql_at` immutable and track re-entries in `latest_mql_at`.
3. **Allowing Opportunities without Buying Committee Contact Roles.** Makes multi-threading and attribution impossible. *Fix:* Gate `SQO` entry on >=1 linked `Contact Role`.

## Execution Artifacts

- `references/framework-notes.md` — Operational blueprint from Winning by Design, GTM Partners, and Forrester/SiriusDecisions
- `templates/output-template.md` — Platform-agnostic CRM schema, lifecycle SLA, and field-ownership template
- `scripts/check-output.py` — Validator enforcing 4 core objects, >=6 lifecycle stages with SLAs, timestamp hygiene, and ownership matrix

## Related Skills

- **crm-data-hygiene**: Deduplication, normalization, and survivorship rules
- **gtm-operations**: Operational cadence, routing, and RevOps governance
- **revenue-capacity-planning**: Headcount and pipeline math downstream of lifecycle conversion rates
- **mql-nurture**: Lifecycle nurture programs for recycled or pre-MQL leads
