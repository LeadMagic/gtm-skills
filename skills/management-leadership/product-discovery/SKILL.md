---
name: product-discovery
description: >-
  Run continuous SaaS product discovery using Teresa Torres Opportunity Solution
  Trees, Marty Cagan 4 Product Risks (Value, Usability, Feasibility, Viability),
  time-boxed assumption test cards with numeric pass/fail thresholds, and
  Shreyas Doshi LNO cadence triage. Use when validating what to build next,
  de-risking a roadmap bet, or separating customer opportunities from solutions.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: management-leadership
  tags: [product-discovery, opportunity-solution-tree, continuous-discovery, product-risks, lno]
  related_skills: [product-operations, customer-research, engineer-to-founder, building-saas, saas-outcomes]
  frameworks:
    - "Marty Cagan — Inspired & Empowered (4 Product Risks & Dual-Track Discovery)"
    - "Teresa Torres — Continuous Discovery Habits (Opportunity Solution Trees)"
    - "Shreyas Doshi — LNO Framework & Pre-Mortems"
---

# Product Discovery

## Overview

Most early-stage and scaling SaaS teams confuse shipping features with creating customer value. When founders or PMs jump straight from a sales request to an engineering ticket, they skip validating whether buyers actually want the capability, can use it, or will pay for it—burning months of engineering capacity on low-adoption launches.

This skill structures dual-track product discovery: anchoring on a measurable business/product outcome, mapping an Opportunity Solution Tree with >=3 evidence-backed customer opportunities, de-risking candidate solutions across all 4 Cagan product risks with numeric pass/fail thresholds, and protecting discovery time with Shreyas Doshi's LNO triage.

## When to Use

- User asks "how should we validate this feature?", "build an Opportunity Solution Tree", or "what should we build next?"
- A roadmap item is driven by a single loud customer or HiPPO opinion without evidence
- Engineering is shipping fast but activation, retention, or expansion metrics are flat
- Founder or PM needs a lightweight, weekly continuous discovery cadence

Do NOT use for:
- Company-wide Product Ops governance and AOR matrices — use `product-operations`
- Broad GTM market sizing or positioning — use `customer-research` or `positioning-messaging`

## Authoritative Foundations

- **Marty Cagan — *Inspired* & *Empowered* (4 Product Risks & Dual-Track Discovery).** Requires validating every product bet before full delivery across four distinct risks: **Value** (will customers buy/use it?), **Usability** (can users figure it out?), **Feasibility** (can engineers build it within constraints?), and **Viability** (does it work for the business—margin, legal, GTM?).
- **Teresa Torres — *Continuous Discovery Habits* (Opportunity Solution Trees).** Separates the **Desired Outcome** root from **Customer Opportunities** (unmet needs, pains, desires observed in interviews) and **Candidate Solutions** (ways to address an opportunity), paired with weekly customer touchpoints.
- **Shreyas Doshi — LNO Framework & Pre-Mortems.** Classifies tasks into **Leverage** (10x impact—customer discovery, assumption tests), **Neighborhood** (good-enough maintenance), and **Overhead** (delegate/automate) so discovery is never crowded out by status meetings.

## Prerequisites

- **Product & business goal:** Current quarter's primary retention, activation, or expansion target.
- **Customer access:** Ability to run 2–3 weekly customer interviews, session replays, or prototype tests.
- **Engineering & design partner:** Technical lead and designer participating in discovery (trio model).

## Step-by-Step Process

### Phase 1: Measurable Product Outcome & Guardrail Tree (Torres)

1. Convert vague output goals (*"launch AI Copilot"*) into a **measurable Product Outcome** (e.g., *"Increase Day-14 workspace activation from 34% to 50% by Q3"*).
2. Set 2 **guardrail metrics** that must not degrade (e.g., *support ticket rate per new workspace <= 1.2*, *p95 API latency <= 400ms*).

### Phase 2: Opportunity Solution Tree (>=3 Opportunities, >=2 Solutions Each)

1. Synthesize customer interviews and support/churn logs into **>=3 distinct, evidence-backed Customer Opportunities** (written as user pain/desire, never disguised features).
2. For the top-ranked opportunity, brainstorm **>=2 distinct Candidate Solutions** so the team compares options rather than falling in love with the first idea.

### Phase 3: 4-Risk Assumption Map & Numeric Test Cards (Cagan)

For the leading candidate solution(s), extract the riskiest assumptions across all four Cagan categories (**Value**, **Usability**, **Feasibility**, **Viability**) and design time-boxed (<=5-day) test cards with **explicit numeric pass/fail thresholds**:
- *Example Value Test:* Painted-door / concierge prototype with 10 ICP users; **Pass >= 7/10** complete the workflow and commit to a pilot date.
- *Example Feasibility Test:* 2-day engineering spike on webhook throughput; **Pass <= 250ms p95** at 500 req/s.

### Phase 4: Weekly Discovery Cadence & LNO Triage (Doshi)

1. Audit the product trio's weekly calendar using **L / N / O**: protect **Leverage** blocks (weekly customer interviews, prototype synthesis, pre-mortems), cap **Neighborhood** work, and automate/eliminate **Overhead**.
2. Run a 20-minute **Pre-Mortem** (*"It's 6 months from now and this launch failed—why?"*) before committing engineering sprints.

### Phase 5: Discovery-to-Delivery Handoff Brief

Summarize validated evidence, remaining risks, non-goals, and instrumentation requirements for the build sprint.

## Output Format

Deliver a structured markdown brief matching `templates/output-template.md`:
1. Measurable Product Outcome & Guardrail Metric Tree
2. Opportunity Solution Tree (>=3 Opportunities, >=2 Solutions per Top Opportunity)
3. 4-Risk Assumption Map & Numeric Test Cards (Value, Usability, Feasibility, Viability)
4. Weekly Continuous Discovery Cadence & LNO Triage
5. Discovery-to-Delivery Handoff Brief
6. Quality Check

## Quality Check

- [ ] Outcome root is measurable with baseline, target, and guardrail metrics
- [ ] At least 3 evidence-backed customer opportunities are separated from solutions
- [ ] At least 2 candidate solutions are evaluated for the top opportunity
- [ ] All 4 Cagan risk categories (Value, Usability, Feasibility, Viability) have mapped assumptions
- [ ] Every test card has a time-box and a numeric pass/fail threshold
- [ ] LNO calendar triage protects weekly customer touchpoints

## Common Pitfalls

1. **Writing solutions disguised as opportunities.** *"Users need a bulk CSV importer"* is a solution; *"Ops leads spend 3 hours re-keying account lists"* is an opportunity. *Fix:* Phrase every opportunity as a customer pain or unmet need.
2. **Testing only Usability and skipping Value.** Users can click through a clean Figma prototype and still never pay for or use the feature. *Fix:* Test Value (willingness to commit time, data, or budget) before writing production code.
3. **Vague test criteria ("see if users like it").** Qualitative enthusiasm without a threshold creates confirmation bias. *Fix:* Lock numeric pass/fail gates before running the test.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Cagan 4 Risks, Torres OST, and Doshi LNO/Pre-Mortems
- `templates/output-template.md` — OST, 4-Risk test card, and LNO cadence deliverable shell
- `scripts/check-output.py` — Executable validator enforcing outcome root, >=3 opportunities, >=2 solutions, 4 risks, and numeric thresholds

## Related Skills

- **product-operations**: Org-wide Product Ops governance, AORs, and decision registers
- **customer-research**: Deep interview guides and VoC synthesis
- **engineer-to-founder**: Translating technical intuition into founder-led discovery
- **building-saas**: End-to-end SaaS architecture and launch execution
- **saas-outcomes**: Connecting product outcomes to ARR and NRR levers
