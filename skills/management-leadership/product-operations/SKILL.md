---
name: product-operations
description: >-
  Build a Product Operations function using Melissa Perri & Denise Tilles's 3
  Pillars (Data & Insights, Customer/Market Research, Process & Governance),
  Product Kata outcome reviews, Matt Mochary AOR ownership (Primary DRI +
  Backup + SOP), and written product review pre-reads. Use when scaling PM
  teams, fixing roadmap chaos, or standing up Product Ops.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: management-leadership
  tags: [product-operations, product-ops, product-kata, aor, governance, roadmap]
  related_skills: [product-discovery, gtm-operations, gtm-leadership, team-management, launch-planning]
  frameworks:
    - "Melissa Perri & Denise Tilles — Product Operations (3 Pillars, O'Reilly 2022)"
    - "Melissa Perri — Escaping the Build Trap (Outcome Strategy & Product Kata)"
    - "Matt Mochary — The Great CEO Within (Areas of Responsibility: Primary + Backup + SOP)"
    - "Shreyas Doshi — Written Product Reviews & Pre-Mortems"
---

# Product Operations

## Overview

As SaaS product organizations grow beyond two or three squads, PMs spend half their week hunting for telemetry, reconciling conflicting customer spreadsheets, and sitting in redundant status meetings. Without Product Ops, leadership falls into the "Build Trap"—measuring velocity by features shipped rather than business outcomes achieved.

This skill designs a lean, high-leverage Product Operations system: a 3-Pillar Charter and Maturity Scorecard, a Mochary-style AOR Matrix with explicit Primary DRI + Backup + SOP per recurring process, an outcome-based Product Kata review template, and a written bi-weekly Product Review & Decision Register.

## When to Use

- User asks to "set up Product Ops", "fix our product review cadence", or "escape the build trap"
- Multiple PMs use inconsistent roadmap formats, metrics definitions, or launch checklists
- Leadership wants outcome-based product governance without adding heavy bureaucracy
- Scaling from 2–3 squads to 5+ squads and needing clear AOR ownership

Do NOT use for:
- Single-feature discovery or Opportunity Solution Trees — use `product-discovery`
- Revenue/RevOps systems and CRM territory planning — use `gtm-operations` or `revenue-capacity-planning`

## Authoritative Foundations

- **Melissa Perri & Denise Tilles — *Product Operations* (O'Reilly, 2022).** Organizes Product Ops around three pillars: **Data & Insights** (business/product telemetry), **Customer & Market Research Insights** (centralized VoC & win/loss), and **Process & Governance** (repeatable planning, launches, and decision rituals).
- **Melissa Perri — *Escaping the Build Trap* (O'Reilly, 2018).** Replaces feature-factory roadmaps with outcome-based strategy and the **Product Kata** (Current State → Target Condition → Next Obstacle → Experiment → Learning).
- **Matt Mochary — *The Great CEO Within* (AOR Matrix).** Eliminates dropped balls by assigning every recurring process one **Primary DRI**, one **Backup DRI**, and a linked **SOP**.
- **Shreyas Doshi — Written Product Reviews & Pre-Mortems.** Replaces slide-deck theater with silent pre-reads, crisp decision prompts, and pre-launch risk classification.

## Prerequisites

- **Org topology:** Number of product squads, PMs, and current planning cadence (quarterly/monthly).
- **Tooling stack:** Product analytics (Amplitude/Mixpanel/PostHog), roadmap/issue tracker (Linear/Jira), and VoC repository.

## Step-by-Step Process

### Phase 1: 3-Pillar Product Ops Charter & Maturity Scorecard

Score each pillar (1 = Ad-hoc, 2 = Emerging, 3 = Repeatable, 4 = Scaled) and assign an explicit **Owner** and **Operating Cadence**:
1. **Data & Insights:** Unified product + ARR metric definitions, self-serve cohort dashboards, experiment readout templates.
2. **Customer & Market Research Insights:** Central VoC repository tagging CS tickets, Gong calls, and win/loss themes; quarterly research synthesis.
3. **Process & Governance:** Outcome-based quarterly planning, Product Review rituals, release readiness, and GTM launch syncs.

### Phase 2: Product Process AOR Matrix (Mochary)

Map every recurring product process (e.g., *Quarterly Outcome Planning*, *Bi-Weekly Product Review*, *Feature Flag / Launch Readiness*, *VoC Monthly Synthesis*, *Telemetry Hygiene*) with:
- **Primary DRI** (1 person—never a committee)
- **Backup DRI** (trained cover for PTO/load spikes)
- **SOP Link / Location** (living playbook, <=1 page)

### Phase 3: Outcome-Based Roadmap & Product Kata Review

Replace date-bound feature lists with a **Product Kata** review block for each strategic bet:
- *Strategic Goal & Metric Target* → *Current State* → *Biggest Obstacle* → *Next Experiment / Bet* → *Expected Learning & Date*.

### Phase 4: Bi-Weekly Product Review Pre-Read & Central Decision Register

1. **Written Pre-Read (2 pages max, shared 24h prior):** 10-minute silent read at meeting start; covers metric deltas, Kata experiments, and explicit **Decision Needed** prompts.
2. **Central Decision Register:** Log `Decision ID`, `Date`, `Owner`, `Context / Options Considered`, `Final Decision`, and `Revisit Trigger` so teams stop re-litigating settled calls.

## Output Format

Deliver a structured markdown playbook matching `templates/output-template.md`:
1. 3-Pillar Product Ops Charter & Maturity Scorecard (with Owners & Cadence)
2. Product Process AOR Matrix (Primary DRI + Backup + SOP)
3. Outcome-Based Roadmap & Product Kata Review
4. Bi-Weekly Product Review Pre-Read & Central Decision Register
5. Quality Check

## Quality Check

- [ ] All 3 Perri/Tilles pillars (Data & Insights, Customer & Market Research, Process & Governance) have owners and cadence
- [ ] Every AOR row specifies 1 Primary DRI, 1 Backup DRI, and an SOP reference
- [ ] Product Kata review tracks outcomes, obstacles, and experiments—not just ship dates
- [ ] Written Product Review format enforces pre-reads and logs entries in a Decision Register

## Common Pitfalls

1. **Turning Product Ops into "Process Police."** Heavy templates that slow PMs down get bypassed. *Fix:* Automate telemetry pulls and keep pre-reads to 2 pages.
2. **Listing "Product Team" as AOR owner.** Group ownership equals zero ownership. *Fix:* Enforce 1 Primary DRI + 1 Backup per Mochary's rule.
3. **Reviewing sprint velocity instead of Product Kata outcomes.** Shipping 40 tickets that do not move activation is the Build Trap. *Fix:* Open every review with outcome metric movement.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Perri/Tilles 3 Pillars, Product Kata, Mochary AORs, and Doshi reviews
- `templates/output-template.md` — Charter, AOR matrix, Product Kata, and Decision Register shell
- `scripts/check-output.py` — Executable validator enforcing all 3 pillars with owners/cadence, AOR primary+backup+SOP, Kata review, and decision register entries

## Related Skills

- **product-discovery**: Squad-level Opportunity Solution Trees and 4-risk testing
- **gtm-operations**: Cross-functional GTM operating cadence and CRM alignment
- **gtm-leadership**: Executive operating cadence and war-room governance
- **team-management**: 1:1s, delegation, and coaching for PM leads
- **launch-planning**: Tiered GTM launch checklists triggered by Process & Governance
