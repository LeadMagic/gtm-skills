# MEDDPICC Evidence Scorecard: Acme Logistics — Enterprise Hub Rollout

## Deal Context

- **Account:** Acme Logistics
- **Opportunity / ACV:** Enterprise Hub Rollout — $144,000 ACV
- **Current Stage -> Target Stage:** Validation -> Proposal
- **Target Close Date:** 2027-01-31
- **Review Date & Owner:** 2026-12-30 — Jesse Ouellette

## MEDDPICC Evidence Scorecard

| Dimension | Status | Named Role / Owner | Verbatim Buyer Evidence & Citation | Gap / Risk |
|---|---|---|---|---|
| **Metrics** | Confirmed | Maya Chen, VP Ops | Baseline: $42k/mo detention / Target: $21k/mo — "Detention fees run $42k/mo across 3 hubs" (2026-12-22) | None |
| **Economic Buyer** | Confirmed | Maya Chen, VP Ops | "I hold the Q1 ops tooling budget up to $200k" (2026-12-22) | None |
| **Decision Criteria** | Confirmed | Marcus Reid, Head of IT | "Okta SAML SSO and <15m API sync latency are mandatory" (2026-12-28) | None |
| **Decision Process** | Confirmed | Maya Chen, VP Ops | Milestones & dates: Pilot review 2027-01-06, VP sign-off 2027-01-15 (2026-12-28) | None |
| **Paper Process** | Confirmed | Elena Vance, Legal | Legal/InfoSec/Procurement dates: InfoSec 2027-01-12, MSA 2027-01-20 (2026-12-28) | None |
| **Identify Pain** | Confirmed | Maya Chen, VP Ops | "Manual dock spreadsheets cause 4-hour truck backups every morning" (2026-12-22) | None |
| **Champion** | Confirmed | Samir Patel, Dir Ops | "Co-authored internal ROI deck for Q1 ops committee" (2026-12-29) | None |
| **Competition** | Confirmed | Maya Chen, VP Ops | "Evaluating against internal spreadsheets and LegacyWMS add-on" (2026-12-22) | None |

## Stage-Exit Gate & Verdict

- **Scorecard Verdict:** ADVANCE
- **Critical Gate Check:** All four mandatory gates (Economic Buyer, Champion, Paper Process, Identify Pain) are Confirmed with dated transcript quotes.
- **Gate Rationale:** Direct EB budget confirmation and dated InfoSec/MSA milestones support advancing to Proposal ahead of 2027-01-31 close.

## CRM Field Reconciliation

| CRM Field | Current CRM Value | Evidence-Backed Value | Required CRM Update |
|---|---|---|---|
| `MEDDPICC_Metrics__c` | Blank | $42k/mo baseline -> $21k/mo target | Update |
| `MEDDPICC_Economic_Buyer__c` | Maya Chen | Maya Chen, VP Ops | Verified |
| `MEDDPICC_Paper_Process__c` | Blank | InfoSec 2027-01-12, MSA 2027-01-20 | Update |

## Action Plan & Open Risks

- **2027-01-06** — Jesse Ouellette: Deliver staging API credentials and pilot success readout
- **Top Deal Risk:** InfoSec queue delay if Okta metadata is not exchanged by 2027-01-08.
