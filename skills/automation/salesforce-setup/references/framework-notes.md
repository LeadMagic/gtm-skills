# Salesforce Setup — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Salesforce Lead/Account/Contact/Opportunity architecture, Marc Benioff's trust/land-and-expand CRM principles, and Force.com Flows/Validation governance.

## 1. Lead vs. Contact/Account Architecture

Choosing between classic **Lead-to-Convert** vs. **Contact-First (Account-Based)** depends on your GTM motion:

| Motion | Recommended Architecture | Key Rule |
|---|---|---|
| **High-Volume Inbound / SMB** | `Lead` object for unvetted inbound -> Convert to `Account + Contact + Opp` on SQL | Enforce `Duplicate Rules` matching `Lead.Email` against existing `Contact.Email` |
| **ABM / Enterprise** | Auto-match incoming leads to existing `Account` via `Website Domain` (LeanData/Flow) | Prevents reps from prospecting Contacts inside open customer Accounts as "new Leads" |

## 2. Force.com Flow & Validation Rule Governance

- **One Record-Triggered Flow per Object/Event:** Consolidate scattered `Before-Save` and `After-Save` Flows per object with explicit entry conditions (`ISCHANGED()`) to prevent recursion and CPU timeout (`10,000 ms` limit).
- **Retire Legacy Automation:** Never mix Workflow Rules, Process Builder, and Flow on the same object; migrate all logic to Flow.
- **Stage-Gate Validation Rules:** Block `StageName` advancement unless required qualification fields (`Amount`, `CloseDate`, `NextStep`, `Economic_Buyer__c`) are populated—always exempt `System Administrator` / integration users only when explicitly documented.

## 3. Reporting & Land-and-Expand Hygiene (Benioff)

Separate **New Business** vs. **Renewal** vs. **Expansion** `Opportunity RecordTypes` (or `Type` picklist) so ARR reports never double-count flat renewals as new-logo bookings. Track `Parent Account` hierarchies cleanly for enterprise subsidiary rollups.

## Operational Audit & Execution Checklist (`salesforce-setup`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Salesforce Architecture — Lead/Account/Contact/Opportunity** — Opportunity stages, forecasting categories, and RevOps object hygiene.; **Marc Benioff** — Trust selling, land-and-expand, customer success in CRM; **Force.com Platform** — Flows, validation, reporting) and hands off cleanly to `crm-toolkit, crm-integration, pipeline-management, hubspot-setup, attio-setup, hiring-agencies` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
