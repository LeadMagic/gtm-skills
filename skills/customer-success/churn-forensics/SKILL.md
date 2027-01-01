---
name: churn-forensics
description: >-
  Use after customer cancellations or quarterly retention reviews to run
  post-cancellation churn forensics. Normalizes vague "budget" reasons into
  root causes, reconciles logo vs GRR/NRR revenue bridges, segments cohorts,
  splits avoidable vs unavoidable churn, and defines win-back eligibility.
  Triggers on: "churn forensics", "churn root cause", "NRR bridge",
  "post-cancellation analysis", "avoidable churn".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: customer-success
  tags: [churn, forensics, nrr, grr, cohorts, retention, customer-success]
  related_skills: [renewal-and-ndr-management, churn-prediction, customer-onboarding, win-loss-analysis]
  frameworks:
    - "Lincoln Murphy (Sixteen Ventures) — Post-Churn Root-Cause Forensics"
    - "Dave Kellogg — SaaS ARR/MRR Bridge & Logo vs Dollar Retention"
    - "Winning by Design — Cohort & Avoidable vs Unavoidable Pareto"
---

# Churn Forensics

## Overview

Most teams stop at CRM picklists where 60% of cancellations are logged as "Budget" or "No Longer Needed" — hiding whether the customer failed to onboard, lost their champion, hit a missing feature, or was mis-sold during discounting. Pre-churn save plays cannot fix systemic acquisition or onboarding leaks.

This skill runs **post-cancellation churn forensics**: normalizing vague exit reasons into actionable root causes, reconciling logo retention against GRR and NRR (`begin + expansion - contraction - churn == end`), segmenting churn by cohort (acquisition channel, sales rep, discount band, onboarding cohort, contract term), decomposing voluntary vs. involuntary vs. contraction, and scoring win-back eligibility.

## When to Use

- User wants to diagnose why churn spiked or NRR dropped in a completed quarter
- CRM churn reasons are dominated by vague "Budget" or "Other" entries
- User needs a reconciled ARR/MRR bridge and cohort-level avoidable vs. unavoidable Pareto

Do NOT use for:
- Pre-renewal save plays and T-120 to T-30 renewal calendars — use `renewal-and-ndr-management`
- Live account health scoring — use `customer-health-scoring`
- Pre-sale prospect win/loss interviews — use `win-loss-analysis`

## Authoritative Foundations

- **Lincoln Murphy — Post-Churn Root-Cause Forensics.** Separates surface excuses ("budget") from the underlying value-gap, onboarding failure, or bad-fit sale, and classifies churn as Avoidable vs. Unavoidable.
- **Dave Kellogg — SaaS Revenue Bridge Accounting.** Enforces exact conservation of ARR/MRR (`Beginning + Expansion - Contraction - Churn == Ending`) and separates Logo Retention from GRR and NRR.
- **Winning by Design — Cohort Segmentation.** Slices churn by acquisition channel, rep, discount band, onboarding cohort, and contract term to isolate where leaks originate.

## Step-by-Step Process

### Phase 1: Reconcile the Revenue & Logo Bridge

Compute and balance `Beginning ARR + Expansion - Contraction - Churn == Ending ARR`, plus:
- **Logo Retention (%)** = `(Starting Logos - Churned Logos) / Starting Logos * 100`
- **GRR (%)** = `(Beginning - Contraction - Churn) / Beginning * 100` (capped at 100%)
- **NRR (%)** = `Ending / Beginning * 100`

### Phase 2: Normalize Vague Reasons & Classify Voluntary / Avoidable

Map raw CRM reasons (especially `"Budget"`) using `assets/churn-reason-taxonomy.csv` into normalized root causes (`Value Gap / Low Adoption`, `Poor Onboarding`, `Champion Departed`, `Product Gap`, `Bad-Fit ICP Sale`, `M&A / Out of Business`, `Involuntary Payment Failure`). Tag every loss as:
- `voluntary` vs `involuntary` vs `contraction`
- `avoidable` vs `unavoidable`

### Phase 3: Segment Cohorts & Run Pareto

Run `scripts/churn-cohort-forensics.py` on `assets/churn-cohort-input.csv` to compute GRR/NRR by cohort (channel, rep, discount band, onboarding cohort, term) and rank root causes by lost ARR (80/20 Pareto).

### Phase 4: Score Win-Back Eligibility

Tag churned accounts using the Win-Back Eligibility Rubric:
- **Tier 1 (Immediate 90-day Win-Back)**: `Champion Departed` or `Product Gap (now shipped)` with healthy historical usage.
- **Tier 2 (6-Month Re-Nurture)**: `Budget / Restructuring` or `Timing` with positive sentiment.
- **Do Not Pursue**: `Bad-Fit ICP Sale` or `Out of Business`.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Executive Retention Summary & Revenue Bridge
2. Normalized Churn Reason Pareto (Avoidable vs. Unavoidable)
3. Cohort Segmentation (Channel, Rep, Discount, Onboarding, Term)
4. Voluntary vs. Involuntary vs. Contraction Breakdown
5. Win-Back Eligibility & Structural Remediation Plan
6. Quality Check

## Quality Check

- [ ] Revenue bridge reconciles exactly: `Beginning + Expansion - Contraction - Churn == Ending`
- [ ] Logo retention, GRR, and NRR are all reported and mathematically consistent
- [ ] Vague "Budget" reasons are decomposed into normalized root causes (not left as a single bucket)
- [ ] Avoidable vs. Unavoidable and Voluntary vs. Involuntary splits are quantified
- [ ] Win-back eligibility rubric classifies accounts into Tier 1, Tier 2, or Do Not Pursue

## Common Pitfalls

1. **Accepting "Budget" at face value.** *Fix:* Audit usage 90 days pre-churn; if DAU/MAU < 20%, reclassify as `Value Gap / Low Adoption`.
2. **Conflating Logo Churn with GRR.** *Fix:* Always report both; losing 10 SMB logos may only be 2% ARR churn, or losing 1 enterprise logo may be 12% ARR churn.
3. **Mixing New-Logo ARR into NRR.** *Fix:* Exclude new-logo bookings from the retention bridge.

## Execution Artifacts

- `references/framework-notes.md` — Revenue bridge math, "budget" normalization rules, and win-back rubric
- `templates/output-template.md` — Complete post-churn forensics deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `scripts/churn-cohort-forensics.py` — Cohort GRR/NRR, bridge validator, and Pareto analyzer (`--json`)
- `assets/churn-reason-taxonomy.csv` — Normalized root-cause taxonomy
- `assets/churn-cohort-input.csv` — Sample cohort & churn event dataset
- `assets/nrr-bridge-mrr-movements.sql` — Read-only SQL query for warehouse MRR/ARR bridge
- `scripts/fixtures/fail-bridge-math.md` — Supporting execution artifact
- `scripts/fixtures/fail-budget-only.md` — Supporting execution artifact
- `scripts/fixtures/fail-grr-mismatch.md` — Supporting execution artifact
- `scripts/fixtures/fail-no-avoidable-split.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **renewal-and-ndr-management**: Pre-renewal execution and T-120 to T-30 save calendars
- **customer-health-scoring**: Leading indicators before churn occurs
- **onboarding-playbook**: Fixing Phase-1 onboarding leaks uncovered by forensics
