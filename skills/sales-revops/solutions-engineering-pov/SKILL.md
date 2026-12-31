---
name: solutions-engineering-pov
description: >-
  Use when scoping, executing, or governing a B2B technical Proof of Value (POV)
  or Proof of Concept (POC). Produces a buyer-aligned POV Charter with
  pre-agreed pass/fail success criteria, weighted decision matrix, data
  isolation plan, dated timeline, and executive readout outline. Triggers on:
  "POV charter", "POC plan", "technical evaluation", "proof of value", "success
  criteria", "technical win", "solutions engineering".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: sales-revops
  tags: [solutions-engineering, pov, poc, presales, technical-win, enterprise-sales]
  related_skills: [meddpicc-qualification, mutual-action-plans, demo-scripts, objection-handling, security-assessments]
  frameworks:
    - "John Care — Mastering Technical Sales (Artech House)"
    - "Peter Cohan — Great Demo! (Do the Last Thing First)"
    - "Presales Collective — Presales Competency Frameworks"
    - "Andy Whyte / MEDDICC — Decision Criteria & Proof of Value Alignment"
---

# Solutions Engineering POV

## Overview

Unbounded POCs burn engineering cycles and stall deals in "science project" limbo. A **Proof of Value (POV) Charter** converts open-ended product trials into a time-boxed, mutually governed evaluation with pre-agreed pass/fail metrics, weighted decision criteria, isolated test data, and a scheduled executive readout that locks in the Technical Win.

## When to Use

- Scoping a technical POC/POV for a mid-market or enterprise opportunity
- Pushing back on an open-ended "give us a sandbox for 60 days" request
- Aligning Sales Engineering, Account Executive, and Buyer Technical Owner on pass/fail criteria
- Structuring a competitive bake-off around weighted Decision Criteria
- Preparing the Technical Win review gate and Executive Readout presentation

Do not use for first-call product demos — use `demo-scripts`. Do not use for commercial/legal close schedules — use `mutual-action-plans`.

## Authoritative Foundations

- **John Care — Mastering Technical Sales (Artech House)** — Codifies the seven-step technical evaluation lifecycle: discovery alignment, written success criteria, mutually agreed timeline, gated execution, and formal Technical Win sign-off.
- **Peter Cohan — Great Demo! (Do the Last Thing First)** — Establishes "Situation -> Illustration -> Do It" proof sequencing so POV test cases prove business outcomes first rather than walking through feature checklists.
- **Presales Collective — Presales Competency Frameworks** — Defines SE/AE co-ownership, scope containment (explicit non-goals), and post-POV value-realization handoffs.
- **Andy Whyte / MEDDICC — Decision Criteria & Proof of Value Alignment** — Ties every POV test case directly to the buyer's weighted Decision Criteria so passing the POV mathematically earns the technical recommendation.

## Step-by-Step Process

### Phase 1: Lock Governance, Dates, & Non-Goals
Name the **Buyer Technical Owner** and **Seller SE Owner**, set fixed **POV Start Date**, **POV End Date** (typically 14–30 days), and schedule the **Decision / Executive Readout Meeting** on or before the End Date. Document explicit **In-Scope** workflows and **Explicit Non-Goals** (integrations, custom features, or production scale excluded from the trial).

### Phase 2: Co-Author Pass/Fail Success Criteria & Weighted Matrix
Map every buyer **Decision Criterion** (with % weight summing to 100%) to at least one concrete **Test Case ID** (`TC1`, `TC2`, ...). For each success criterion, lock four fields before provisioning access:
1. **Baseline** (current-state metric)
2. **Target Threshold** (numeric or binary acceptance bar)
3. **Measurement Method** (how both teams verify it)
4. **Pass/Fail Rule** (unambiguous binary rule)

### Phase 3: Environment Isolation, Execution & Readout
Specify environment type (sandbox vs dedicated tenant), synthetic/masked data isolation rules, and security boundaries. Execute weekly checkpoints against the dated timeline, hold the **Technical-Win Review Gate**, and deliver the 5-part **Executive Readout** to the Economic Buyer and Champion.

## Output Format

Deliver a structured Markdown POV Charter matching `templates/output-template.md`:
- **Charter Header:** Account, Opportunity, POV Start/End Dates, Decision Meeting Date, Buyer Technical Owner, Seller SE Owner.
- **Scope & Explicit Non-Goals:** Included workflows and excluded items.
- **Success Criteria (Pass/Fail):** Table with Criterion ID, Baseline, Target Threshold, Measurement Method, Pass/Fail Rule.
- **Weighted Decision-Criteria Matrix:** Criterion, Weight %, Linked Test Case ID(s), Target Score.
- **Environment & Data-Isolation Plan:** Tenant isolation, PII/data masking, access expiry.
- **Evaluation Timeline & Technical-Win Gate:** Dated milestones culminating in Decision Meeting.
- **Executive Readout Outline:** Structured 5-slide/section readout agenda.

## Quality Check

- Every success criterion includes non-empty **Baseline**, **Target Threshold**, **Measurement Method**, and **Pass/Fail Rule**.
- Fixed `Start Date`, `End Date`, and `Decision Meeting Date` are present, with `Decision Meeting Date <= End Date`.
- Both `Buyer Technical Owner` and `Seller SE Owner` are named (no `TBD`).
- At least 2 explicit **Non-Goals** are stated.
- Every row in the Weighted Decision-Criteria Matrix maps to `>= 1` Test Case ID.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic rules pass.

## Common Pitfalls

- **Provisioning before criteria are signed:** Never spin up a trial tenant until the Buyer Technical Owner agrees in writing to the Pass/Fail rules.
- **Missing non-goals:** Without explicit exclusions, buyers treat the POV as free custom implementation.
- **Testing production PII in a trial:** Always mandate synthetic or masked datasets unless full InfoSec clearance is complete.
- **No Decision Meeting on the calendar at kickoff:** If the readout isn't booked on Day 1, the POV drifts past End Date.

## Execution Artifacts

- `references/framework-notes.md` — John Care evaluation lifecycle, Cohan proof sequencing, and worked hypothetical POV Charter excerpt.
- `templates/output-template.md` — Fillable POV Charter template.
- `scripts/check-output.py` — Deterministic validator checking criteria completeness, date ordering, owners, non-goals, and test-case coverage.

## Related Skills

- `meddpicc-qualification` — Connect POV Decision Criteria to the broader MEDDPICC deal scorecard.
- `mutual-action-plans` — Feed Technical Win completion into the commercial/legal close plan.
- `demo-scripts` — Structure the initial discovery-backed demo before proposing a POV.
- `security-assessments` — Handle enterprise InfoSec questionnaires triggered during POV setup.
- `objection-handling` — Address technical or competitive objections surfaced during test cases.
