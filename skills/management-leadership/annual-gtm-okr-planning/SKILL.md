---
name: annual-gtm-okr-planning
description: >-
  Use when running company-wide annual GTM strategy and OKR planning,
  translating ARR and NDR board targets into functional Sales, Marketing, CS,
  Product, and RevOps OKRs. Produces 3-5 Objectives with single-owner KRs,
  a quarterly roadmap, dependency map, and Stop/Not-Doing list.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: management-leadership
  tags: [okr, annual-planning, gtm-strategy, arr, ndr, executive-planning, leadership]
  related_skills: [gtm-leadership, revenue-capacity-planning, gtm-metrics, board-meeting-prep, executive-operating-cadence]
  frameworks:
    - "John Doerr — Measure What Matters (OKR Alignment & Stretch Scoring)"
    - "Christina Wodtke — Radical Focus (Weekly OKR Cadence & Four-Square)"
    - "Mark Roberge — The Sales Acceleration Formula (Bottom-Up Annual GTM Planning)"
    - "Matt Mochary — The Great CEO Within (Annual Operating Plan & Stop List)"
---

# Annual GTM OKR Planning

## Overview

Annual GTM planning breaks down when the board hands leadership an ARR and NDR number, and each department writes disconnected wish-list goals in isolation. Marketing optimizes MQL volume while Sales needs enterprise pipeline; CS targets logo retention while Product ships unmonetized features.

This skill translates top-level ARR and NDR board targets into 3–5 company-wide GTM Objectives, a functional OKR cascade across Sales, Marketing, CS, Product, and RevOps with single-owner numeric Key Results, a quarterly initiative roadmap, a cross-functional dependency map, budget-allocation guardrails, and an explicit Stop / Not-Doing list.

## When to Use

- Running Q4/Q1 annual GTM operating plan and OKR kickoff
- Translating board-approved Net New ARR, NDR, and CAC Payback targets into functional goals
- Resolving conflicting departmental KPIs across Sales, Marketing, CS, Product, and RevOps
- Resetting mid-year GTM priorities when pipeline or retention misses plan

Do NOT use for:
- Weekly/monthly executive meeting agendas and pre-read memos — use `executive-operating-cadence`
- Rep headcount, quota capacity, and ramp math — use `revenue-capacity-planning`

## Authoritative Foundations

- **John Doerr — *Measure What Matters* (OKR Alignment & Stretch Scoring).** Distinguishes committed KRs (1.0 expected, e.g., ARR floor) from aspirational KRs (0.7 target) and enforces top-down + bottom-up alignment so every functional KR ladders to a company Objective.
- **Christina Wodtke — *Radical Focus* (Weekly OKR Cadence & Four-Square).** Keeps OKRs alive after January by pairing every Objective with a weekly confidence score (1–10), health metrics, and a 4-week priority commit.
- **Mark Roberge — *The Sales Acceleration Formula* (Bottom-Up Annual GTM Planning).** Anchors top-line ARR goals in bottom-up unit economics: lead-to-close conversion rates, ACV, rep ramp curves, and CAC payback limits.
- **Matt Mochary — *The Great CEO Within* (Annual Operating Plan & Stop List).** Forces focus by pairing every annual plan with a single DRI per KR, explicit resource guardrails, and a written list of initiatives the company will NOT fund.

## Step-by-Step Process

### Phase 1: Board Target & Unit-Economics Anchor
1. **Top-Line Targets:** Lock `Ending ARR`, `Net New ARR`, `Gross Revenue Retention (GRR)`, `Net Dollar Retention (NDR)`, and `CAC Payback / Burn Multiple` ceiling.
2. **Bottom-Up Sanity Check:** Verify pipeline coverage ratio (e.g., `3.5x–4.0x` open pipeline per Net New ARR) and expansion contribution before setting departmental KRs.

### Phase 2: 3–5 Company GTM Objectives & Numeric Key Results
Draft 3–5 qualitative, inspiring Company Objectives. Under each, define 3–4 measurable Key Results with:
- **Baseline → Target** (e.g., `NDR 104% → 112%`)
- **Single DRI** (one named executive, never "Sales & Marketing")
- **Commit vs. Stretch** designation

### Phase 3: Functional OKR Cascade & Dependency Map
Cascade company KRs across **Sales**, **Marketing**, **Customer Success**, **Product**, and **RevOps**, then map every cross-functional handoff (e.g., *Marketing enterprise ABM launch depends on RevOps intent-scoring live by Feb 15*).

### Phase 4: Quarterly Roadmap, Budget Guardrails & "Not Doing / Stop" List
1. **Quarterly Sequencing:** Assign major initiatives to Q1–Q4 so Q1 is not overloaded.
2. **Budget Guardrails:** Set CAC payback ceiling, headcount hiring gates, and tool-spend cap.
3. **Explicit Stop List:** Name at least 3 tempting initiatives, segments, or channels the team will explicitly stop or defer this year.

## Output Format

Deliver a complete annual GTM plan matching `templates/output-template.md`:
1. Top-Level ARR & NDR Target Anchor
2. Company GTM Objectives & Key Results (3–5 Objectives)
3. Functional OKR Cascade (Sales, Marketing, CS, Product, RevOps)
4. Quarterly Initiative Roadmap & Budget Guardrails
5. Cross-Functional Dependency Map
6. Explicit "Not Doing / Stop" List
7. Quality Check

## Quality Check

- [ ] Top-level anchor states exact ARR, Net New ARR, NDR, and CAC Payback/efficiency targets
- [ ] 3–5 Company Objectives each have numeric KRs with baseline, target, and a single named owner
- [ ] Functional cascade covers Sales, Marketing, CS, Product, and RevOps
- [ ] Cross-functional dependency table names provider, consumer, deliverable, and due date
- [ ] Explicit "Not Doing / Stop" list names >=3 concrete deprioritized initiatives

## Common Pitfalls

1. **Assigning two owners to one Key Result.** Shared ownership guarantees missed targets. *Fix:* Enforce 1 single DRI per KR in the OKR table.
2. **Writing tasks instead of measurable outcomes as KRs.** "Launch new outbound sequence" is an initiative, not a KR. *Fix:* Pair every KR with a numeric metric delta (`0% → 25%` or `$4.2M → $6.8M`).
3. **Skipping the Stop List.** Adding new annual OKRs without cutting existing work causes team burnout and 0.3 scores across the board. *Fix:* Require >=3 explicit Stop items before finalizing Q1.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Doerr OKRs, Wodtke Radical Focus, Roberge bottom-up GTM math, and Mochary AOP guardrails
- `templates/output-template.md` — Annual GTM OKR plan template with ARR anchor, OKR tables, roadmap, dependencies, and Stop list
- `scripts/check-output.py` — Executable validator enforcing ARR/NDR anchor, 3–5 Objectives with numeric KRs + single owners, quarterly roadmap, dependency table, and Stop list

## Related Skills

- **gtm-leadership**: Executive leadership frameworks and cross-functional alignment
- **revenue-capacity-planning**: Bottom-up rep headcount, ramp, and quota capacity modeling
- **gtm-metrics**: Funnel, retention, and SaaS efficiency metric definitions
- **board-meeting-prep**: Packaging annual targets and quarterly progress for the board
- **executive-operating-cadence**: Weekly/monthly/quarterly review rhythm to track these OKRs
