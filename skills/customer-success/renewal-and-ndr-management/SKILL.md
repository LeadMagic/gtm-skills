---
name: renewal-and-ndr-management
description: >-
  Use when managing SaaS renewals, building a T-120 to T-30 renewal calendar,
  reconciling GRR and Net Dollar Retention (NDR) ARR bridges, or preparing
  commercial renewal proposals. Produces a renewal calendar, verified ARR bridge,
  risk-tier routing table, and contract notice checklist. Triggers on: "renewal
  playbook", "NDR calculation", "GRR bridge", "net dollar retention", "renewal
  calendar", "auto-renewal notice", "renewal risk".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: customer-success
  tags: [renewals, ndr, grr, customer-success, arr-bridge, retention]
  related_skills: [cs-playbooks, churn-prevention, expansion-selling, qbr-planning, revenue-forecasting]
  frameworks:
    - "TSIA — LAER (Land, Adopt, Expand, Renew)"
    - "Lincoln Murphy — Customer Success Desired Outcome Principles"
    - "Nick Mehta & Gainsight — The Customer Success Economy"
    - "Jacco van der Kooij — Winning by Design Bowtie (NDR)"
    - "Dave Kellogg — SaaS NDR and GRR Metric Standards (Kellblog)"
---

# Renewal and NDR Management

## Overview

Renewals fail when teams treat them as a T-30 procurement task instead of a T-120 value-realization and commercial workflow. This skill builds a repeatable **Renewal & NDR Operating Package**: a T-120/T-90/T-60/T-30 renewal calendar, an auditable **ARR Bridge** with exact **GRR** and **NDR** math (excluding new-logo ARR), a **Risk-Tier Routing Table**, and a **Renewal Proposal & Notice Checklist**.

## When to Use

- Structuring a quarterly or cohort renewal forecast and ARR bridge
- Auditing GRR and NDR calculations to ensure new-logo ARR is excluded
- Running a T-120 to T-30 renewal execution cadence for strategic or mid-market accounts
- Routing red/yellow renewal risk accounts to executive sponsors or save plays
- Checking contractual auto-renewal opt-out deadlines, CPI/uplift caps, and license true-ups

Do not use for day-1 implementation handoffs — use `customer-onboarding`. Do not use for net-new logo pipeline forecasting — use `revenue-forecasting`.

## Authoritative Foundations

- **TSIA — LAER (Land, Adopt, Expand, Renew)** — Separates Expand and Renew as distinct operating motions with dedicated telemetry, milestone gates, and commercial ownership.
- **Lincoln Murphy — Customer Success Desired Outcome Principles** — Anchors renewal readiness in verified Required Outcome plus Appropriate Experience rather than lagging usage vanity metrics.
- **Nick Mehta & Gainsight — The Customer Success Economy** — Establishes red/yellow/green health scoring, executive sponsor escalation triggers, and T-120 renewal playbooks.
- **Jacco van der Kooij — Winning by Design Bowtie (NDR)** — Models recurring revenue compounding on the right side of the bowtie where NRR/NDR drives enterprise valuation more than net-new acquisition alone.
- **Dave Kellogg — SaaS NDR and GRR Metric Standards (Kellblog)** — Enforces strict cohort-level ARR bridge accounting: `GRR = (Start - Churn - Contraction) / Start` and `NDR = (Start - Churn - Contraction + Expansion) / Start`, strictly excluding new-logo ARR.

## Step-by-Step Process

### Phase 1: Reconcile the Cohort ARR Bridge (GRR & NDR)
Extract **Starting ARR**, **Gross Churn**, **Contraction**, and **Expansion** (upsell + cross-sell on existing cohort only; **zero new-logo ARR**). Compute:
- `Ending ARR = Starting ARR - Churn - Contraction + Expansion`
- `GRR % = ((Starting ARR - Churn - Contraction) / Starting ARR) * 100`
- `NDR % = ((Starting ARR - Churn - Contraction + Expansion) / Starting ARR) * 100`

### Phase 2: Build the T-120 to T-30 Renewal Calendar
Anchor all milestones strictly before `Renewal Date` in chronological order:
- **T-120:** Risk & value audit, executive sponsor check, contract terms pull.
- **T-90:** EBR / QBR value realization review, expansion/true-up scoping.
- **T-60:** Renewal proposal issued, notice/auto-renewal window verified.
- **T-30:** Procurement/legal follow-up, PO tracking, final signature.

### Phase 3: Route Risk Tiers & Verify Proposal Checklist
Assign each account to **Green**, **Yellow**, or **Red** with explicit escalation SLAs and save-play owners. Complete the contract checklist covering **Notice Window**, **Auto-Renewal Opt-Out Deadline**, **Price Uplift %**, and **Seat/Usage True-Up**.

## Output Format

Deliver a structured Markdown package matching `templates/output-template.md`:
- **Cohort & Renewal Context:** Segment/cohort, Renewal Date, Notice / Auto-Renewal Opt-Out Deadline.
- **ARR Bridge & Retention Metrics:** Explicit dollar figures for Starting ARR, Churn, Contraction, Expansion, Ending ARR, GRR %, and NDR % (marked hypothetical when using sample numbers).
- **Renewal Calendar (T-120 to T-30):** Dated milestones ordered prior to Renewal Date with owners and exit evidence.
- **Risk-Tier Routing Table:** Green / Yellow / Red triggers, SLA, escalation owner, and play.
- **Renewal Proposal Checklist:** Notice window, opt-out deadline, uplift, true-up, and multi-year options.

## Quality Check

- Recomputed `GRR` and `NDR` match stated percentages within `0.1` percentage points, and `Ending ARR` reconciles exactly.
- Zero new-logo ARR is included in Expansion or NDR.
- T-120, T-90, T-60, and T-30 milestones are strictly ordered chronologically and all occur before `Renewal Date`.
- Notice window and auto-renewal opt-out deadline are explicitly stated with dates.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic math and date checks pass.

## Common Pitfalls

- **Polluting NDR with new-logo ARR:** Counting new customers in Expansion inflates NDR and masks cohort decay.
- **Missing auto-renewal notice deadlines:** Losing track of a 60-day opt-out window damages buyer trust or forces emergency discounting.
- **Single-threaded renewals:** If your only contact left 4 months ago, T-30 outreach is already too late; verify multi-threading at T-120.
- **Confusing GRR (>100% impossible) with NDR:** GRR is capped at 100.0% because it excludes expansion.

## Execution Artifacts

- `references/framework-notes.md` — Kellogg ARR bridge formulas, LAER renewal handoff rules, and worked hypothetical cohort example.
- `templates/output-template.md` — Fillable Renewal & NDR Management template.
- `scripts/check-output.py` — Deterministic validator recomputing GRR/NDR within 0.1pp, checking milestone ordering, and verifying notice deadlines.

## Related Skills

- `cs-playbooks` — Operationalize day-to-day CSM health and lifecycle plays.
- `churn-prevention` — Execute structured save plays for Yellow and Red accounts.
- `expansion-selling` — Run upsell and cross-sell motions surfaced at T-90.
- `qbr-planning` — Structure the T-90 executive business review around Desired Outcomes.
- `revenue-forecasting` — Roll up renewal and expansion tranches into company ARR forecasts.
