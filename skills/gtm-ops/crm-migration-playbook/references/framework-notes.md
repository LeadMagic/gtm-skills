# CRM Migration Playbook — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented RevOps and CRM implementation methodologies. Authors, communities, and vendors are cited for educational reference only and do not imply endorsement.

## 1. Matthew Volm / RevOps Co-op — CRM Migration & Cutover Checklists

**Core Premise:** A CRM migration is a high-risk production cutover, not a simple CSV import. Success depends on freezing schema drift early, rehearsing with full production volume, and gating rep access behind automated parity checks.

| Cutover Phase | Window | Primary Gate | Exit Criteria |
|---|---|---|---|
| **Schema & Hygiene Freeze** | T-14 to T-7 | Dedupe & picklist lock | <0.5% duplicate domains; zero unmapped active picklists |
| **Full-Volume Dress Rehearsal** | T-7 to T-3 | Sandbox ETL + UAT | 100% load scripts timed; 10-rep UAT sign-off |
| **Write Freeze & Delta Cutover** | T-1 to T+0 | Production cutover | Source read-only; delta loaded; integrations re-pointed |
| **Reconciliation & Hypercare** | T+1 to T+7 | Parity & rep triage | 0.0% open-deal dollar variance; SLA routing verified |

## 2. Jeff Ignacio — RevOps Systems Governance & Data Stewardship

**Core Premise:** Migrating every legacy custom field transfers years of technical debt into a clean system. Ignacio's governance model enforces three rules:
1. **Field Utility Audit:** Any custom field with <5% population over the last 12 months or no owner/report dependency is archived to cold storage (Snowflake/BigQuery/S3) rather than recreated in the target CRM.
2. **Canonical Picklist Normalization:** Collapse free-text or redundant picklists (e.g., 14 variations of `Lead Source`) into a governed taxonomy before ETL transformation.
3. **System-of-Record Contract:** Define which system owns each field post-cutover (CRM vs. Billing vs. MAP) so newly connected integrations do not overwrite migrated values.

## 3. Salesforce Ben / HubSpot Partner — ID Crosswalk & Association Methodology

**Core Premise:** Relational integrity across HubSpot, Salesforce, and Attio depends on deterministic parent-first loading and immutable external IDs.

| Load Step | Object | Key Requirement | Common Failure Avoided |
|---|---|---|---|
| 1 | Users / Owners | Map active + inactive reps to target user IDs or fallback queue | Deals assigned to generic admin user |
| 2 | Companies / Accounts | Upsert with `legacy_crm_id` + normalized `domain` | Duplicate parent accounts |
| 3 | Contacts / People | Match `legacy_account_id` → target Account ID; preserve email opt-out | Orphaned contacts & compliance violations |
| 4 | Deals / Opportunities | Map stage history, close date, ARR, and `ContactRole` associations | Lost pipeline attribution & forecast history |
| 5 | Engagements | Attach Emails, Calls, Notes, Tasks via `legacy_parent_id` crosswalk | Reps losing call notes on active deals |

## 4. Worked Hypothetical Example: HubSpot → Salesforce Migration

**Scenario:** Acme Cloud (120 employees, $18M ARR) migrates 14,200 Companies, 48,500 Contacts, 3,100 Deals ($11.4M open pipeline), and 190,000 Engagements from HubSpot to Salesforce.

- **Dedupe Gate:** Normalized domain matching merged 640 duplicate HubSpot Companies; 9,800 unengaged Contacts (>36 months, zero deals) were archived to S3 Parquet instead of Salesforce.
- **Crosswalk:** Created `Legacy_HubSpot_ID__c` (External ID, Unique) on Account, Contact, Opportunity, and Task.
- **Reconciliation Result:**
  - Source Open Pipeline: `$11,420,500` across 412 open deals.
  - Target Open Pipeline: `$11,420,500` across 412 open deals (`$0` variance, `0.00%` delta).
  - Association Audit: 99.94% of Engagements attached; remaining 114 orphaned tasks tied to deleted test contacts were logged and closed.
- **Rollback Trigger (Not Fired):** Defined as >0.5% open pipeline variance or >2h broken Marketo/Chili Piper sync after cutover window.
