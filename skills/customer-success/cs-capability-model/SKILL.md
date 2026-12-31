---
name: cs-capability-model
description: >-
  Design a scalable Customer Success operating model using the 7 CS
  Capabilities RACI matrix, segment Cost-to-Serve unit economics (% of ARR),
  onboarding specialization, anti-Concierge CS guardrails, and the ABC²AI
  cadence. Use when structuring CS headcount, fixing CSM burnout, or scaling
  post-sale delivery across SMB, Mid-Market, and Enterprise.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: customer-success
  tags: [customer-success, operating-model, raci, cost-to-serve, segmentation, abc2ai]
  related_skills: [cs-playbooks, customer-onboarding, renewal-and-ndr-management, expansion-selling, qbr-planning]
  frameworks:
    - "Jay Nathan & Jeff Breunsbach (ChiefCustomerOfficer.io) — 7 CS Capabilities & ABC²AI Loop"
    - "Jan Young — Repeatable Customer Revenue System (Cost-to-Serve Unit Economics)"
    - "Dan Steinman — Customer Success Maturity & Segmentation"
---

# Customer Success Capability Model

## Overview

When SaaS companies scale past early founder-led support, they often default to "Concierge CS": assigning a single CSM to do everything for every account—support tickets, implementation, training, QBRs, renewals, and upsells. The result is burned-out CSMs, bloated post-sale COGS, and inconsistent retention.

This skill replaces ad-hoc heroics with a structured CS operating model: a 7-Capability RACI matrix across SMB, Mid-Market, and Enterprise, a Cost-to-Serve unit-economics table as a percentage of ARR, anti-Concierge escalation triggers, and the 6-step ABC²AI strategic account cadence.

## When to Use

- User asks to "design our CS org structure", "fix CSM capacity", or "model CS cost-to-serve"
- CSMs are drowning in reactive support tickets and ad-hoc onboarding requests
- Leadership needs clear RACI boundaries between CS, Support, Onboarding, Sales, and Product
- User is segmenting post-sale delivery into SMB, Mid-Market, and Enterprise tiers

Do NOT use for:
- Writing individual stage playbooks or crisis comms — use `cs-playbooks`
- Designing a standalone onboarding checklist — use `customer-onboarding`

## Authoritative Foundations

- **Jay Nathan & Jeff Breunsbach (ChiefCustomerOfficer.io) — 7 CS Capabilities & ABC²AI Loop.** Separates post-sale work into seven distinct capabilities (**Support**, **Onboarding**, **Adoption**, **Engagement**, **Feedback**, **Renewal**, **Expansion**), rejects "Concierge CS" where one person does everything, and operationalizes strategic accounts via the 6-step **ABC²AI** loop (*Assess, Build, Commit, Collaborate, Adopt, Impact*).
- **Jan Young — Repeatable Customer Revenue System.** Establishes post-sale unit economics by measuring Revenue per Account alongside **Cost-to-Serve** (CSM, onboarding, support, and engineering assist hours as a percentage of ARR) so high-touch CS is funded only where ACV justifies it.
- **Dan Steinman — *Customer Success* (Wiley).** Defines CS organizational maturity stages and segment-appropriate engagement models (tech-touch, pooled, named CSM) so delivery scales ahead of churn.

## Prerequisites

- **Segment ARR & account counts:** Number of customers and average ACV in SMB, Mid-Market, and Enterprise.
- **Loaded role costs:** Fully loaded hourly/annual cost estimates for CSM, Onboarding Specialist, Support Engineer, and Solutions/Engineering Assist.
- **Current retention metrics:** Gross Revenue Retention (GRR) and Net Dollar Retention (NDR) by segment.

## Step-by-Step Process

### Phase 1: Segment & Maturity Diagnostic (Steinman)

1. Segment the customer base by ACV and complexity (e.g., SMB `<$10K`, Mid-Market `$10K–$50K`, Enterprise `$50K+`).
2. Score current CS maturity (Reactive Firefighting → Repeatable Playbooks → Segmented Specialization → Revenue Engine).
3. Identify where "Concierge CS" is occurring (e.g., Enterprise CSMs acting as Tier-1 support or custom solutions engineers).

### Phase 2: 7-Capability RACI Ownership Matrix

Map all **7 CS Capabilities** across **SMB**, **Mid-Market**, and **Enterprise**. Enforce the strict rule: **exactly one Accountable (`A`) owner per capability per segment**:

1. **Support** — Reactive break/fix, SLA triage, bug routing
2. **Onboarding** — Technical setup, data migration, first-value milestone
3. **Adoption** — Product usage depth, workflow activation, enablement
4. **Engagement** — Executive sponsors, QBRs, stakeholder alignment
5. **Feedback** — VoC synthesis, feature requests, product council routing
6. **Renewal** — Commercial renewal execution, risk mitigation, contracting
7. **Expansion** — Seat growth, cross-sell, CSQL handoff / closing

### Phase 3: Segment Cost-to-Serve Unit Economics (Jan Young)

For each segment, calculate annual hours and fully loaded cost across **CSM**, **Onboarding**, **Support**, and **Engineering Assist**, then compute **Cost-to-Serve as % of ARR**:
- **Target Guardrails:** SMB `<10%` of ARR (tech-touch / pooled), Mid-Market `10–15%` of ARR, Enterprise `15–20%` of ARR (capped to protect 75%+ SaaS gross margin).
- Flag any segment where Cost-to-Serve exceeds guardrail and specify the lever (automation, pooled onboarding, or minimum ACV floor).

### Phase 4: Onboarding Specialization & Anti-Concierge Escalation Triggers

Define hard boundaries so CSMs do not absorb non-CSM work:
- **Onboarding handoff gate:** Dedicated Onboarding Specialist (or automated flow in SMB) owns Day 0–30; CSM takes over only after *Time-to-First-Value* milestone passes.
- **Anti-Concierge triggers:** Explicit rules for when a request routes to Support (how-to/bug), Product (custom feature), or Paid Professional Services (bespoke data migration >4 hours).

### Phase 5: ABC²AI Strategic Account Cadence

Operationalize the 6-step **ABC²AI** loop for Enterprise and top Mid-Market accounts:
1. **Assess** — Audit account health, baseline outcomes, and stakeholder map (Day 1–15 / Pre-QBR).
2. **Build** — Co-author the Success Plan and measurable 90-day milestones.
3. **Commit** — Secure executive sponsor sign-off on mutual commitments and dates.
4. **Collaborate** — Run bi-weekly working sessions with power users and champions.
5. **Adopt** — Track feature activation against the Success Plan; trigger enablement if stalled.
6. **Impact** — Quantify realized ROI in EBR/QBR and feed insights into Renewal/Expansion.

## Output Format

Deliver a structured markdown blueprint matching `templates/output-template.md`:
1. Segment & CS Maturity Diagnostic
2. 7-Capability RACI Ownership Matrix (SMB / Mid-Market / Enterprise)
3. Segment Cost-to-Serve Unit Economics Table (% of ARR)
4. Onboarding Specialization & Anti-Concierge CS Guardrails
5. ABC²AI Strategic Account Cadence (all 6 steps)
6. Quality Check

## Quality Check

- [ ] All 7 CS Capabilities (Support, Onboarding, Adoption, Engagement, Feedback, Renewal, Expansion) are mapped
- [ ] Every capability-segment cell has exactly one Accountable (`A`) role
- [ ] Cost-to-Serve table includes CSM, onboarding, support, and engineering assist hours as % of ARR
- [ ] Anti-Concierge CS escalation triggers define clear handoffs to Support and Paid Services
- [ ] All 6 ABC²AI steps (Assess, Build, Commit, Collaborate, Adopt, Impact) have owners and cadence

## Common Pitfalls

1. **Assigning two Accountable owners in RACI.** "Shared accountability" means nobody owns the outcome. *Fix:* Lock exactly one `A` per capability per segment.
2. **Omitting Onboarding and Engineering Assist from Cost-to-Serve.** Counting only CSM salary hides 30–50% of true post-sale COGS. *Fix:* Include all four labor buckets as % of ARR.
3. **Letting Enterprise CSMs act as Concierge Support.** High-paid strategic CSMs answering password/API tickets destroy capacity. *Fix:* Enforce ticket deflection and Support SLA routing.
4. **Skipping the Commit step in ABC²AI.** Success plans written only by the CSM without customer executive sign-off sit unused. *Fix:* Require explicit customer sponsor commitment before execution.

## Execution Artifacts

- `references/framework-notes.md` — Notes on Nathan/Breunsbach 7 Capabilities & ABC²AI, Jan Young Cost-to-Serve, and Steinman maturity
- `templates/output-template.md` — RACI, Cost-to-Serve, and ABC²AI deliverable shell
- `scripts/check-output.py` — Executable validator enforcing all 7 capabilities, cost-to-serve ratios, and all 6 ABC²AI steps

## Related Skills

- **cs-playbooks**: Stage-by-stage tactical playbooks and health scoring
- **customer-onboarding**: Detailed Day 0–30 implementation workflows
- **renewal-and-ndr-management**: Commercial renewal forecasting and save plays
- **expansion-selling**: Upsell/cross-sell motions for Green accounts
- **qbr-planning**: Executive Business Review structure for the Impact step
