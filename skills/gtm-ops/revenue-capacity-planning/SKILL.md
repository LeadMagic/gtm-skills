---
name: revenue-capacity-planning
description: >-
  Build a bottom-up SaaS revenue capacity plan using rep ramp curves, P50
  attainment and attrition haircuts, pipeline coverage bridges, balanced
  territory allocation, phased hiring triggers, and Jeff Ignacio's PEAS/FAST
  RevOps governance. Use when setting annual ARR targets, sizing AE/SDR
  headcount, or auditing quota capacity.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [revops, capacity-planning, quota, ramp, pipeline-coverage, peas, territory]
  related_skills: [gtm-operations, revenue-forecasting, pipeline-management, gtm-metrics, sales-team-building]
  frameworks:
    - "Jeff Ignacio — PEAS (Process, Enablement, Advisory, Systems) & FAST Governance"
    - "Stephen G. Diorio & Chris Hummel — Revenue Operations (Wiley, 2022)"
    - "Rosalyn Santa Elena — Pavilion RevOps & Territory/Capacity Alignment"
    - "Mark Roberge — The Sales Acceleration Formula (Rep Ramp & Hiring Curves)"
    - "Dave Kellogg — Attainment-Adjusted Capacity & SaaS Unit Economics"
---

# Revenue Capacity Planning

## Overview

The classic board-plan mistake in SaaS is multiplying target headcount by street quota (`10 AEs x $1M = $10M`). Naive top-down math ignores that new reps take 4–6 months to ramp, only 55–70% of ramped reps hit 100% quota, reps churn mid-year, and pipeline generation lags hiring.

This skill builds a bottom-up, attainment-adjusted revenue capacity model paired with a Marketing/SDR pipeline coverage bridge, balanced territory design, phased hiring triggers, and Jeff Ignacio's PEAS readiness scorecard.

## When to Use

- User asks to "build a sales capacity model", "size AE/SDR headcount for next year's ARR plan", or "audit quota capacity"
- Leadership wants to know if the current team and pipeline can hit Q1–Q4 bookings targets
- Territories are unbalanced or new-hire ramp is dragging down team attainment
- RevOps needs a PEAS readiness gate before releasing hiring budget

Do NOT use for:
- Weekly deal-level commit/upside forecasting — use `revenue-forecasting`
- Day-to-day CRM workflow configuration — use `gtm-operations` or `crm-integration`

## Authoritative Foundations

- **Jeff Ignacio — PEAS & FAST Frameworks.** Evaluates RevOps readiness to support headcount growth across **Process**, **Enablement**, **Advisory**, and **Systems** (**PEAS**), governed by **Focus**, **Alignment**, **Simplicity**, and **Teamwork** (**FAST**).
- **Stephen G. Diorio & Chris Hummel — *Revenue Operations* (Wiley, 2022).** Connects commercial capacity directly to Marketing, Sales, and CS resource allocation as one unified revenue system.
- **Rosalyn Santa Elena — Pavilion RevOps & The RevOps Collective.** Operationalizes balanced territory carving, realistic quota-to-OTE ratios (4x–5x), and cross-functional capacity handoffs.
- **Mark Roberge — *The Sales Acceleration Formula*.** Models monthly rep ramp cohorts and hiring lead times so headcount additions match proven onboarding throughput rather than hockey-stick wishcasting.
- **Dave Kellogg — Attainment-Adjusted Capacity.** Enforces realistic capacity haircuts: `Effective Capacity = Ramped Rep Months x Monthly Quota x P50 Attainment Rate x (1 - Attrition Haircut)`.

## Prerequisites

- **ARR bookings target:** Quarterly/annual New ARR + Expansion ARR plan.
- **Historical rep metrics:** Average sales cycle (days), win rate, ACV, ramp time (months to full productivity), historical P50 attainment %, and annual rep attrition %.
- **Demand metrics:** Current SQL/SQO conversion rates and Marketing/SDR pipeline contribution %.

## Step-by-Step Process

### Phase 1: Bottom-Up Ramp & Attainment-Adjusted Capacity Model (Roberge / Kellogg)

Never use `Headcount x Quota`. Model Months 1–12 explicitly by cohort:
1. **Ramp Curve:** Define monthly productivity % (e.g., M1: `0%`, M2: `0%`, M3: `25%`, M4: `50%`, M5: `75%`, M6+: `100%`).
2. **Attainment Haircut:** Apply historical P50/average attainment (e.g., `75–85%` of street quota) to convert theoretical capacity into **Expected Bookings Capacity**.
3. **Attrition Haircut:** Subtract expected annualized rep turnover (e.g., `12–18%` buffer) and backfill lag (2–3 months).
4. **Over-Assignment Ratio:** Set street quota sum at `1.15x–1.25x` of the company bookings target to absorb attainment variance.

### Phase 2: Pipeline Coverage & Demand-Dependency Bridge

1. Compute required **Starting Qualified Pipeline** per quarter: `Target Bookings / Win Rate` (typically `3.0x–4.0x` coverage depending on sales cycle).
2. Break down pipeline supply by source: **Marketing Inbound/PLG**, **SDR Outbound**, **AE Self-Sourced**, and **Partner/CSQL**.
3. Flag any **Pipeline Deficit** where AE capacity exists but Marketing/SDR cannot generate enough SQOs within the sales-cycle lag.

### Phase 3: Balanced Territory & Account Allocation Plan (Santa Elena)

Distribute TAM/ICP accounts so every rep has equivalent **Expected Pipeline Potential** (not just equal zip codes or raw company counts), capped at manageable active-account loads per segment.

### Phase 4: Phased Hiring-Trigger Cohort Schedule

Replace calendar-only hiring with **gate-based triggers**:
- Release Cohort 2 only when Cohort 1 reaches >=70% ramp milestones AND rolling 90-day pipeline coverage stays >=3.0x.

### Phase 5: PEAS Readiness Gate & FAST Governance (Ignacio)

Score readiness (1–5) across all 4 **PEAS** pillars (**Process**, **Enablement**, **Advisory**, **Systems**) before scaling headcount, and lock **FAST** quarterly review rules.

## Output Format

Deliver a structured markdown model matching `templates/output-template.md`:
1. Bottom-Up Ramp & Attainment-Adjusted Capacity Model (Months 1–12)
2. Pipeline Coverage & Marketing/SDR Demand-Dependency Bridge
3. Balanced Territory & Account Allocation Plan
4. Phased Hiring-Trigger Cohort Schedule
5. PEAS Readiness Scorecard & FAST Governance Checklist
6. Quality Check

## Quality Check

- [ ] Capacity model explicitly applies a monthly ramp curve, P50 attainment haircut, and attrition haircut
- [ ] Pipeline coverage bridge reconciles required SQOs against Marketing, SDR, and AE sources
- [ ] Territory allocation balances expected pipeline potential across segments
- [ ] Hiring schedule ties new cohorts to measurable pipeline and ramp triggers
- [ ] PEAS scorecard covers all 4 pillars (Process, Enablement, Advisory, Systems) with owners

## Common Pitfalls

1. **Multiplying street headcount by street quota.** Ignoring ramp, attainment, and attrition overstates capacity by 25–40%. *Fix:* Always apply ramp curves and P50 attainment + attrition haircuts.
2. **Hiring AEs without funding Marketing/SDR pipeline lead time.** Adding 5 AEs without 3.5x pipeline coverage produces idle reps and missed quarters. *Fix:* Model the pipeline bridge 1–2 sales cycles ahead of AE start dates.
3. **Carving territories by headcount/geography instead of ICP potential.** Unequal territories cause top reps to miss while others sandbag. *Fix:* Balance by scored ICP account potential.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Ignacio PEAS/FAST, Diorio & Hummel, Santa Elena, Roberge, and Kellogg
- `templates/output-template.md` — Capacity model, pipeline bridge, territory, and PEAS scorecard shell
- `scripts/check-output.py` — Executable validator enforcing ramp + attainment + attrition haircuts, pipeline bridge, and all 4 PEAS pillars
- `scripts/fixtures/fail-hollow-skeleton.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-peas.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-pipeline-bridge.md` — Supporting execution artifact
- `scripts/fixtures/fail-naive-headcount-quota.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact
- `scripts/territory-quota-planner.py` — Supporting execution artifact
- `assets/territory-balance-sheet.csv` — Supporting execution artifact

## Related Skills

- **gtm-operations**: Core CRM, lifecycle, and RevOps execution
- **revenue-forecasting**: In-quarter commit and pipeline coverage tracking
- **pipeline-management**: Stage-by-stage conversion and velocity hygiene
- **gtm-metrics**: CAC payback, magic number, and unit economics
- **sales-team-building**: Interviewing, onboarding, and quota-to-OTE design
