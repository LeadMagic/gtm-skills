# CRM Migration Playbook: [Company Name] ([Source CRM] → [Target CRM])

**Migration Lead (DRI):** [Name, Role]
**Target Go-Live Date (T+0):** [YYYY-MM-DD]
**Source CRM:** [HubSpot / Salesforce / Attio]
**Target CRM:** [HubSpot / Salesforce / Attio]

## Migration Scope & Source Baseline

| Object | Source Total Records | Records to Migrate | Archived / Excluded | Baseline Metric / Notes |
|---|---|---|---|---|
| Accounts / Companies | [Count] | [Count] | [Count] | [e.g., Deduplicated by domain] |
| Contacts / People | [Count] | [Count] | [Count] | [e.g., Preserving opt-out flags] |
| Deals / Opportunities | [Count] | [Count] | [Count] | [e.g., $X.XM open pipeline / $X.XM closed-won] |
| Engagements (Email/Call/Note) | [Count] | [Count] | [Count] | [e.g., Last 24 months active] |

## Pre-Migration Dedupe & Integration Freeze Gate

- **Dedupe Rules:** [e.g., Merge Companies by root domain; merge Contacts by exact email; archive inactive >36mo]
- **Schema Freeze Date:** [YYYY-MM-DD]
- **Connected Integrations Action Plan:**
  - [Integration 1, e.g., Marketo/HubSpot MAP]: [Pause / Re-point / Retire] — Owner: [Name]
  - [Integration 2, e.g., Outreach/Salesloft]: [Pause / Re-point / Retire] — Owner: [Name]
  - [Integration 3, e.g., Stripe/Billing]: [Pause / Re-point / Retire] — Owner: [Name]

## Source-to-Target Object & Field Mapping

| Object | Source Field | Target Field | Data Type | Transformation / Picklist Map | Action |
|---|---|---|---|---|---|
| Account | [source_field] | [target_field] | [String/Picklist] | [Mapping rule or normalization] | [Migrate / Drop] |
| Contact | [source_field] | [target_field] | [String/Email] | [Mapping rule or opt-out sync] | [Migrate / Drop] |
| Deal | [source_field] | [target_field] | [Currency/Picklist] | [Stage 1-6 mapping + ARR logic] | [Migrate / Drop] |
| Activity | [source_field] | [target_field] | [DateTime/Text] | [Parent ID lookup via crosswalk] | [Migrate / Drop] |

## Legacy ID Crosswalk & Association Load Order

1. **External ID Field:** `[legacy_crm_id field name]` created as unique indexed external ID on all target objects.
2. **Load Sequence:**
   - Step 1: [Users / Owners] → `[Owner mapping table]`
   - Step 2: [Accounts / Companies] → `[Match key: legacy_crm_id]`
   - Step 3: [Contacts / People] → `[Parent lookup: legacy_account_id]`
   - Step 4: [Deals / Opportunities] → `[Parent lookup + ContactRole join]`
   - Step 5: [Engagements / Notes / Emails] → `[Polymorphic parent lookup]`

## T-14 to T+7 Cutover Timeline

| Window | Milestone | Owner | Exit Criteria |
|---|---|---|---|
| T-14 | Schema & dedupe freeze | [Owner] | [Criteria] |
| T-7 | Full-volume sandbox dress rehearsal | [Owner] | [Criteria] |
| T-3 | Rep UAT sign-off (10 deals end-to-end) | [Owner] | [Criteria] |
| T-1 | Source CRM read-only write freeze | [Owner] | [Criteria] |
| T+0 | Final delta load + integration re-point | [Owner] | [Criteria] |
| T+1 to T+7 | Daily reconciliation & hypercare triage | [Owner] | [Criteria] |

## Post-Migration Reconciliation Checks

| Check | Source Value | Target Value | Variance | Tolerance | Status |
|---|---|---|---|---|---|
| Open Deals Count | [Source #] | [Target #] | [Diff] | 0 | [Pending/Pass] |
| Open Pipeline Sum ($) | [$ Source] | [$ Target] | [$ / %] | 0.0% | [Pending/Pass] |
| Closed-Won ARR (LTM $) | [$ Source] | [$ Target] | [$ / %] | 0.0% | [Pending/Pass] |
| Active Accounts Count | [Source #] | [Target #] | [Diff] | <0.1% | [Pending/Pass] |
| Engagement Attachment % | [100%] | [Target %] | [Diff] | >99.5% | [Pending/Pass] |

## Rollback Triggers & Reversion Protocol

- **Quantitative Rollback Triggers:**
  - [Trigger 1: e.g., Open pipeline dollar variance > 0.5% after T+0 delta load]
  - [Trigger 2: e.g., >1% of open deals missing primary contact or owner]
  - [Trigger 3: e.g., Critical lead routing or billing sync down > 2 hours post-cutover]
- **Reversion Steps:** [1. Keep source CRM read-only snapshot intact for 14 days; 2. Re-point integrations back to source; 3. Unlock source CRM for reps; 4. Export any T+0 delta records]

## Quality Check

- [ ] Source baseline records exact object counts and pipeline dollar totals
- [ ] Field mapping table covers Accounts, Contacts, Deals, and Activities
- [ ] `legacy_crm_id` crosswalk and parent-first load sequence are defined
- [ ] T-14 to T+7 cutover timeline has named owners and write-freeze window
- [ ] Reconciliation checks verify both record counts and pipeline dollar parity
- [ ] Rollback triggers include numeric thresholds and concrete reversion steps
