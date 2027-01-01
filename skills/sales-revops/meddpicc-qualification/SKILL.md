---
name: meddpicc-qualification
description: >-
  Use when qualifying enterprise B2B deals, running MEDDPICC deal reviews, auditing
  stage-exit readiness, or reconciling CRM qualification fields. Produces an
  evidence-backed MEDDPICC scorecard with verbatim buyer citations, gate status,
  and stage-advance verdict. Triggers on: "MEDDPICC scorecard", "MEDDPICC
  qualification", "deal qualification audit", "stage-exit gate", "champion test",
  "economic buyer verification".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: sales-revops
  tags: [meddpicc, qualification, enterprise-sales, deal-review, stage-gates, crm]
  related_skills: [pipeline-management, revenue-forecasting, deal-desk, meeting-prep, buyer-indecision]
  frameworks:
    - "Andy Whyte — MEDDICC (meddicc.com)"
    - "Jack Napoli & Dick Dunkel — MEDDIC Methodology"
    - "John McMahon — The Qualified Sales Leader"
    - "Force Management — Command of the Message"
    - "Winning by Design — SPICED (Jacco van der Kooij)"
---

# MEDDPICC Qualification

## Overview

Enterprise deals slip when CRM stages reflect rep optimism instead of buyer evidence. This skill produces an auditable **MEDDPICC Evidence Scorecard** across all eight dimensions (**M**etrics, **E**conomic Buyer, **D**ecision Criteria, **D**ecision Process, **P**aper Process, **I**dentify Pain, **C**hampion, **C**ompetition), reconciles gaps against CRM fields, and issues a binary **ADVANCE** or **BLOCKED** stage-exit verdict.

## When to Use

- Qualifying a mid-market or enterprise opportunity ($50K+ ACV or multi-stakeholder buying committee)
- Preparing for a weekly pipeline inspection, forecast call, or deal desk review
- Auditing whether a deal has earned progression to Proposal, Negotiation, or Commit
- Testing whether a supposed "Champion" has real power and inside access
- Reconciling call transcripts and email threads against stale CRM qualification fields

Do not use for designing the overarching CRM stage architecture — use `pipeline-management`. Do not use for building a buyer-facing close timeline — use `mutual-action-plans`.

## Authoritative Foundations

- **Andy Whyte — MEDDICC (meddicc.com)** — Operationalizes the eight-letter qualification scorecard with explicit confidence levels, continuous re-scoring after every buyer interaction, and the rule that no deal advances to Proposal without a tested Champion and engaged Economic Buyer.
- **Jack Napoli & Dick Dunkel — MEDDIC Methodology** — Originators of the PTC qualification discipline separating a Coach (friendly insider) from a true Champion (power, influence, personal win, and willingness to sell internally).
- **John McMahon — The Qualified Sales Leader** — Establishes stage-exit inspection and "anti-happy-ears" forecasting where Commit deals require verifiable buyer evidence rather than rep assertions.
- **Force Management — Command of the Message** — Connects Identify Pain and Metrics to defensible value drivers (required capabilities, positive business outcomes, and before/after proof).
- **Winning by Design — SPICED (Jacco van der Kooij)** — Bridges early-stage discovery (Situation, Pain, Impact, Critical Event) directly into MEDDPICC's Metrics, Identify Pain, and Decision Process fields.

## Step-by-Step Process

### Phase 1: Gather Raw Buyer Evidence
Collect call notes, transcripts, emails, RFP/security questionnaires, and current CRM fields. Separate **buyer-stated evidence** (verbatim quotes, dates, documents) from **rep inference**.

### Phase 2: Score All 8 MEDDPICC Dimensions
For each dimension, assign a status (`Confirmed`, `Partial`, or `Open`) using strict evidence rules:
1. **Metrics (M):** Quantified baseline, target outcome, and business-case owner. If unquantified, mark `Open` and flag for discovery.
2. **Economic Buyer (EB):** Named executive with final budget/sign-off authority, direct engagement logged, and personal priority confirmed.
3. **Decision Criteria (DC):** Technical, commercial, and security/compliance criteria ranked by buyer weight.
4. **Decision Process (DP):** Dated evaluation steps, approvers by role, and final selection date.
5. **Paper Process (PP):** Dated legal, infosec/privacy, and procurement milestones with named internal owners.
6. **Identify Pain (I):** Trigger event, quantified cost of inaction, and urgency tied to a business deadline.
7. **Champion (C):** Named contact distinct from (or explicitly dual-hatted with) the EB, tested via an internal action they took on your behalf.
8. **Competition (C):** Named alternatives (including status quo / build-in-house) and your defensible differentiator.

### Phase 3: Enforce Stage-Exit Gate & CRM Reconciliation
Compare current stage requirements against confirmed evidence. Issue `BLOCKED` if critical gates (Champion tested, EB engaged, Metrics or explicit Open flag, dated Decision/Paper Process for late stages) lack `Confirmed` evidence. Map every gap to a CRM field update and a dated next action.

## Output Format

Deliver a structured Markdown scorecard matching `templates/output-template.md`:
- **Deal Context:** Account, deal name, ACV, target close date, current stage, target next stage, review date.
- **MEDDPICC Evidence Scorecard:** Table covering all 8 dimensions with Status (`Confirmed` / `Partial` / `Open`), Named Contact/Owner, Verbatim Buyer Evidence & Citation (source + date), and Gap / Risk.
- **Stage-Exit Gate & Verdict:** Binary `ADVANCE` or `BLOCKED` verdict with explicit gate-check rationale.
- **CRM Field Reconciliation:** Side-by-side table of CRM field, current value, evidence-backed value, and update action.
- **Action Plan & Open Risks:** Dated next steps with owner and verification criteria.

## Quality Check

- Every `Confirmed` dimension cites a verbatim buyer quote or dated artifact (call transcript, email, or document) — never a bare rep claim.
- Champion and Economic Buyer are distinct named roles (or explicitly documented as dual-hatted founder/executive in SMB).
- Paper Process and Decision Process both contain dated milestones and named buyer roles.
- Metrics includes a baseline and target value (or is explicitly flagged `Open`).
- Verdict is `BLOCKED` whenever late-stage critical gates lack `Confirmed` evidence.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic rules pass.

## Common Pitfalls

- **Confusing a Coach with a Champion:** A friendly user who likes the demo but cannot get you in front of the Economic Buyer is a Coach, not a Champion.
- **Empty Paper Process until week of close:** Legal, InfoSec, and Procurement routinely add 3–6 weeks; map them before Proposal.
- **Rep-invented ROI metrics:** Never mark Metrics `Confirmed` using vendor benchmark math the buyer has not validated.
- **Advancing stages on activity:** "Demo completed" is an activity, not buyer-evidenced Decision Criteria confirmation.

## Execution Artifacts

- `references/framework-notes.md` — Detailed scoring rubric, Champion test protocol, and worked hypothetical scorecard excerpt.
- `templates/output-template.md` — Fillable MEDDPICC Evidence Scorecard template.
- `scripts/check-output.py` — Deterministic validator checking all 8 dimensions, citations, roles, dates, and gate logic.
- `references/transcript-evidence-protocol.md` — Supporting execution artifact
- `scripts/fixtures/fail-advance-open-eb.md` — Supporting execution artifact
- `scripts/fixtures/fail-eb-equals-champion.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-dimensions.md` — Supporting execution artifact
- `scripts/fixtures/fail-unquoted-confirmed.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact
- `scripts/meddpicc-risk-scorer.py` — Supporting execution artifact
- `assets/deal-inspection-scorecard.csv` — Supporting execution artifact
- `assets/meddpicc-evidence.schema.json` — Supporting execution artifact

## Related Skills

- `pipeline-management` — Design stage architecture and exit criteria across the full funnel.
- `mutual-action-plans` — Convert Decision Process and Paper Process into a buyer-facing close plan.
- `revenue-forecasting` — Roll up MEDDPICC confidence into Commit, Best Case, and Pipeline tranches.
- `deal-desk` — Structure non-standard pricing, terms, and approval workflows.
- `buyer-indecision` — Diagnose and resolve late-stage status-quo hesitation.
