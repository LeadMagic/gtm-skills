# CRM Lifecycle Architecture — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented GTM architecture methodologies. Frameworks and organizations are cited solely for educational reference.

## 1. Jacco van der Kooij (Winning by Design) — Bowtie Revenue Architecture

**Core Premise:** Revenue does not stop at `Closed-Won`. A CRM data model must instrument the entire Bowtie:
- **Left Side (Acquisition):** `Subscriber -> MQL -> SAL -> SQL -> SQO -> Closed-Won`.
- **Right Side (Impact & Growth):** `Onboarding -> Adoption -> Renewal -> Expansion`.
- **Pipeline Separation:** Track `New Business`, `Expansion`, and `Renewal` as distinct `Opportunity/Deal` record types so ARR growth is decomposed into New Logo, GRR, and NRR.

## 2. Sangram Vajre (GTM Partners) — MOVE Framework

**Core Premise:** Lifecycle transitions should reflect **buyer-verified commitments** (e.g., agreed next step with Economic Buyer), not internal rep tasks (e.g., "sent 3 emails"). Align Marketing, Sales, and CS around shared stage definitions before automating workflows.

## 3. Forrester / SiriusDecisions — B2B Revenue Waterfall

**Core Premise:** B2B deals are won by **Buying Groups**, not lone leads.

### Buying Committee & Handoff Governance
| Concept | Operational Rule |
|---|---|
| **Buying Committee / Contact Roles** | Require >=1 linked Contact with an explicit role (`Champion`, `Economic Buyer`, `Technical Evaluator`) before an Opportunity enters `SQO`. |
| **SAL Acceptance Gate** | SDR/AE must accept or reject an `MQL` within the SLA (e.g., 4 business hours for hand-raisers, 24 hours for PQLs) with a structured rejection reason. |
| **Immutable Stage Stamps** | Record `first_entered_<stage>_at` (write-once) and `latest_entered_<stage>_at` (updatable on recycle) to preserve cohort velocity. |

## 4. Worked Hypothetical Example

Suppose **SignalDock** (`example.com`) unifies HubSpot Marketing + Salesforce Sales:
- **Schema:** Parent/Child `Account` linked via `ParentId`, `Contact` auto-matched by `canonical_domain`, `Opportunity` split into `New_Logo` and `Expansion`, and `OpportunityContactRole` required at `SQO`.
- **SLA:** Inbound Demo `MQL` -> `SAL` SLA is 2 business hours; unworked MQLs escalate to Sales Manager Slack alert at hour 3.
- **Velocity Hygiene:** `First_MQL_Date__c` is locked on first qualification; recycled leads update `Latest_MQL_Date__c` and increment `MQL_Count__c`.
