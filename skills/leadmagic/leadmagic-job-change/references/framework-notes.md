# LeadMagic Job Change Detection — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Signal-Based Selling, Champion Tracking Methodology, ColdIQ Trigger Selling, and Winning by Design's Bowtie Model.

## 1. Job-Change Signal Routing Matrix (Bowtie Coverage)

A job-change event has opposite commercial implications depending on where the person sits in your CRM:

| Contact History | Signal Meaning | Priority & SLA | Action / Playbook |
|---|---|---|---|
| **Closed-Won Champion -> New ICP Account** | Warmest expansion / new-logo entry point | **P1 (`< 24h`)** | AE/CSM sends personal note (`Day 15–45` in new role) referencing past win |
| **Open Opp Stakeholder Left** | Immediate deal-stall / champion-loss risk | **P1 (`< 4h`)** | Alert AE + Manager in Slack; multi-thread to replacement immediately |
| **Active Customer Exec Departed** | Renewal / NRR contraction risk | **P1 (`< 24h`)** | CSM schedules executive alignment with incoming leader |
| **Past Closed-Lost Evaluator -> New ICP Account** | Fresh budget/stack reset window | **P2 (`< 48h`)** | Route to tailored "new role, clean slate" outbound sequence |

## 2. ColdIQ Timing Window (The 30–60 Day Sweet Spot)

Do not pitch on Day 1 of a new job (they are still setting up laptops and HR). Wait **14–30 days** for initial onboarding, then reach out during **Days 30–75** when new leaders audit existing tools and set 90-day priorities.

## 3. Replacement Mapping Guardrail

Every time a champion departs an active customer or open deal, immediately run a role search (`find_people_by_role`) on the **original** account to identify their replacement within 7 days.

## Operational Audit & Execution Checklist (`leadmagic-job-change`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to Signal-Based Selling, Champion Tracking Methodology, ColdIQ Trigger Selling, Winning by Design Bowtie rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (Contact list with CRM ID or stable external ID; Account ownership rules; Active opportunity list) and hands off cleanly to `job-change-play, signal-scoring, pipeline-management, expansion-selling` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
