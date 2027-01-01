# CRM Lifecycle Architecture Blueprint: [Company or Organization]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Target CRM Platform(s):** [Platform-Agnostic / Salesforce / HubSpot / Attio]

## Canonical Object & Relationship Schema

| Object | Grain & Hierarchy | Key Identifiers | Relationships & Cardinality |
|---|---|---|---|
| `Account` | [Company entity; supports Parent/Child hierarchy] | [`account_id`, `canonical_domain`] | [1:N Contacts, 1:N Opportunities] |
| `Contact / Lead` | [Unified person record (or Lead auto-converted on match)] | [`contact_id`, `email`] | [N:1 Account, N:M Opportunities] |
| `Opportunity / Deal` | [Commercial deal: `New Business`, `Expansion`, `Renewal`] | [`deal_id`, `deal_type`] | [N:1 Account, 1:N Buying Roles] |
| `Buying Committee` | [Junction linking Contact to Deal with buying role] | [`deal_id` + `contact_id`, `role`] | [Champion, Economic Buyer, Evaluator] |

## Revenue Lifecycle Stage Definitions & SLAs

| Stage | Entry Criteria | Exit Criteria | Owner | Response / Action SLA |
|---|---|---|---|---|
| `Subscriber` | [Opted-in email or product signup] | [Meets ICP + intent/PQL threshold] | Marketing | [Automated nurture] |
| `MQL` | [Demo request or ICP + score >= threshold] | [SDR/AE accepts (SAL) or recycles] | Marketing -> SDR | [4 business hours] |
| `SAL` | [Rep accepts MQL for active outreach] | [Discovery call booked & held] | SDR / AE | [5 business days] |
| `SQL` | [Discovery confirms pain, authority, timeline] | [Qualified Opportunity created (SQO)] | AE | [7 business days] |
| `SQO` | [Scoped Opportunity + >=1 Contact Role linked] | [Closed-Won or Closed-Lost] | AE | [Stage-by-stage forecast review] |
| `Closed-Won` | [Signed order form / active subscription] | [Onboarding kickoff completed] | AE -> CS | [24-hour CS handoff] |
| `Expansion` | [Active customer hits seat/usage/tier trigger] | [Upsell/Cross-sell Closed-Won] | CS / AM | [48-hour expansion review] |

## Timestamp Hygiene & Funnel Velocity Rules

- **Immutable First-Touch Stamps:** [`first_entered_<stage>_at` written once via automation; never overwritten on recycle]
- **Recycled / Latest Stamps:** [`latest_entered_<stage>_at` + `recycle_count` updated when a disqualified lead re-qualifies]
- **Stage-Skip & Velocity Calculation:** [Disallow skipping `SQO` without `SQL`; compute cycle time from `first_entered` deltas]

## Cross-Object Field Ownership Matrix

| Field / Attribute | Object | System / Team Owner | Write Access | Read-Only For |
|---|---|---|---|---|
| `Lifecycle_Stage` | Contact / Account | [RevOps Automation] | [Workflows / RevOps] | [All Reps (use disposition fields)] |
| `Lead_Source / First_UTM` | Contact | [Marketing Ops] | [First-touch capture] | [Sales, CS] |
| `ARR_Delta / Close_Date` | Opportunity | [AE + Deal Desk] | [AE (pre-close), Finance (closed)] | [Marketing, CS] |
| `Health_Score / Renewal_Date` | Account | [CS + Billing / Warehouse] | [Reverse-ETL / CS Ops] | [Sales, Marketing] |

## Quality Check

- [ ] Schema defines Account hierarchy, Contact/Lead, Opportunity types, and Buying Committee roles
- [ ] Lifecycle table specifies >=6 stages with entry/exit criteria, owner, and SLA
- [ ] Timestamp hygiene separates immutable `first_entered` from `latest_entered` stamps
- [ ] Field ownership matrix assigns single authoritative owners across GTM teams
