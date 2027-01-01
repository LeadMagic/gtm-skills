---
name: mutual-action-plans
description: >-
  Use when building a buyer-facing Mutual Action Plan (MAP), aligning post-demo
  evaluation and procurement milestones, or preventing end-of-quarter deal slip.
  Produces a shared milestone table, paper-process swimlane, and value-summary
  box with named buyer/seller owners. Triggers on: "mutual action plan", "mutual
  close plan", "MAP", "procurement timeline", "deal close plan", "go-live plan".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: sales-revops
  tags: [mutual-action-plan, close-plan, enterprise-sales, procurement, deal-execution]
  related_skills: [meddpicc-qualification, deal-desk, pipeline-management, transparency-selling, customer-onboarding]
  frameworks:
    - "Todd Caponi — The Transparency Sale (mutual close plans)"
    - "Force Management — Close Plan Discipline"
    - "Sam Jacobs / Pavilion — Executive Deal Inspection"
    - "Winning by Design — Bowtie Mutual Milestones (Jacco van der Kooij)"
---

# Mutual Action Plans

## Overview

Late-stage deals slip when sellers track internal close dates while buyers navigate unmapped legal, security, privacy, and procurement queues. A **Mutual Action Plan (MAP)** is a shared, buyer-facing operating schedule working backward from the buyer's target go-live date. It pairs every milestone with a named buyer role, a named seller role, explicit dependencies, and observable exit evidence.

## When to Use

- Transitioning out of technical validation into commercial, security, and legal review
- Working backward from a buyer's hard go-live or critical-event date
- Aligning multi-stakeholder buying committees (Champion, IT/InfoSec, Legal, Procurement, CFO)
- Eliminating end-of-quarter surprises and "we didn't know procurement needed 3 weeks" slips
- Standardizing Sales-to-CS handoff milestones before signature

Do not use for internal MEDDPICC scoring — use `meddpicc-qualification`. Do not use for technical POV pass/fail test plans — use `solutions-engineering-pov`.

## Authoritative Foundations

- **Todd Caponi — The Transparency Sale (mutual close plans)** — Advocates transparent, buyer-empathy close plans that surface friction early (legal redlines, security questionnaires, budget sign-off) rather than hiding timeline risk behind optimism.
- **Force Management — Close Plan Discipline** — Enforces backward scheduling from the buyer's positive business outcome date, requiring dated exit criteria and named accountability on both sides.
- **Sam Jacobs / Pavilion — Executive Deal Inspection** — Treats MAPs as the primary executive inspection artifact for Commit deals, exposing unengaged procurement or security owners weeks before close.
- **Winning by Design — Bowtie Mutual Milestones (Jacco van der Kooij)** — Connects pre-signature commercial milestones directly to post-signature onboarding and first-value dates across the revenue bowtie.

## Step-by-Step Process

### Phase 1: Anchor the Value Summary & Go-Live Date
Confirm the buyer's **Critical Event / Target Go-Live Date** and summarize the agreed business outcomes in a 3–5 line Value Summary Box at the top of the MAP so every approver (Legal, InfoSec, CFO) sees why the timeline matters.

### Phase 2: Backward-Schedule the Paper-Process Swimlane
Map the five mandatory paper-process tracks with realistic lead times **prior to** Target Signature Date:
1. **Security & InfoSec Review** (SOC 2 / questionnaire / architecture review)
2. **Privacy & DPA Review** (GDPR/CCPA data processing addendum)
3. **Legal Redlines** (MSA / order form terms)
4. **Procurement & Vendor Onboarding** (vendor portal, W-9/banking, PO issuance)
5. **Final Signature** (scheduled strictly after Security, Privacy, Legal, and Procurement complete)

### Phase 3: Build the Milestone Table & Confirm Cadence
Assign every milestone a unique ID (`M1`, `M2`, ...), **Start Date**, **Due Date**, **Dependencies** (strictly earlier IDs), **Buyer Owner** (named role), **Seller Owner** (named role), **Exit Evidence**, and **Status**. Record the **Last Confirmed With Buyer** date and review weekly with the Champion.

## Output Format

Deliver a clean, buyer-ready Markdown MAP matching `templates/output-template.md`:
- **Plan Header:** Account, Opportunity, Target Go-Live Date, Target Signature Date, Last Confirmed Date.
- **Value Summary Box:** Agreed business problem, quantified target outcome, and critical event.
- **Mutual Milestone Table:** ID, Milestone, Start Date, Due Date, Depends On, Buyer Owner, Seller Owner, Exit Evidence, Status.
- **Paper-Process Swimlane:** Dedicated dated rows for Security, Privacy, Legal, Procurement, and Signature.
- **Open Risks & Cadence:** Weekly check-in schedule and escalation path.

## Quality Check

- `Target Signature Date` is strictly on or after all Security, Privacy, Legal, and Procurement due dates.
- Every milestone lists non-TBD **Buyer Owner** and **Seller Owner** roles plus dated **Exit Evidence**.
- No circular dependencies or dependency inversions (a milestone cannot depend on a milestone due after its own start/due date).
- `Last Confirmed Date` is populated with a real `YYYY-MM-DD` date.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic checks pass.

## Common Pitfalls

- **One-sided "Seller Action Plan":** Listing only rep tasks turns the MAP into a nag list; buyers must co-own every approval step.
- **Sequential legal + security when they can run in parallel:** Launch InfoSec and Legal redlines concurrently to save 2–3 weeks.
- **Signature date before PO issuance:** Enterprise procurement often requires an approved PO before DocuSign signature; model PO issuance explicitly.
- **Stale MAPs:** A MAP not confirmed with the buyer in the last 14 days is fiction; always stamp `Last Confirmed Date`.

## Execution Artifacts

- `references/framework-notes.md` — Backward-scheduling rules, standard enterprise lead-time benchmarks, and worked hypothetical MAP excerpt.
- `templates/output-template.md` — Buyer-facing Mutual Action Plan template.
- `scripts/check-output.py` — Deterministic validator checking date ordering, owner completeness, dependencies, and confirmation date.
- `scripts/fixtures/fail-circular-dependency.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-buyer-owner.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-paper-track.md` — Supporting execution artifact
- `scripts/fixtures/fail-out-of-order-dates.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact
- `scripts/map-schedule-validator.py` — Supporting execution artifact
- `assets/enterprise-map-swimlanes.yaml` — Supporting execution artifact
- `assets/map-milestone-template.csv` — Supporting execution artifact

## Related Skills

- `meddpicc-qualification` — Score internal deal evidence before committing to a MAP.
- `solutions-engineering-pov` — Run the technical evaluation milestones that feed into the MAP.
- `deal-desk` — Resolve non-standard commercial or legal redlines surfaced in the Paper-Process swimlane.
- `transparency-selling` — Frame candid timeline and risk conversations with buyers.
- `customer-onboarding` — Execute the post-signature onboarding milestones anchored in the MAP.
