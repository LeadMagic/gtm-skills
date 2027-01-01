---
name: cohort-retention-analysis
description: >-
  Use when building warehouse-native SQL cohort retention analyses, logo vs.
  NRR/GRR matrices, or diagnosing why retention curves fail to flatten.
  Produces portable SQL (Postgres/BigQuery/Snowflake), cohort matrices, segment
  comparisons, and curve-flattening action plans.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: analytics
  tags: [cohort-analysis, retention, nrr, grr, sql, saas-metrics, pmf]
  related_skills: [gtm-metrics, event-analytics, renewal-and-ndr-management, churn-prediction]
  frameworks:
    - "Brian Balfour — Retention Curves & PMF Flattening"
    - "Lenny Rachitsky — B2B SaaS Retention Benchmarks"
    - "David Skok — SaaS Cohort Economics & Negative Churn"
    - "dbt Semantic Layer — Metric Definition Standards"
---

# Cohort Retention Analysis

## Overview

Blended churn averages hide whether new signups are retaining better than last year's cohorts or whether expansion is masking logo bleed. Worse, ad-hoc spreadsheet pivots drift across teams when anchor events, billing intervals, and reactivation rules are undocumented.

This skill builds a warehouse-native SQL cohort retention analysis (portable across Postgres, BigQuery, and Snowflake) covering Logo Retention, Gross Revenue Retention (GRR), and Net Revenue Retention (NRR), paired with segment comparisons and Brian Balfour's curve-flattening diagnosis.

## When to Use

- User asks to "build a cohort retention query", "calculate NRR/GRR by cohort", or "diagnose retention curve flattening"
- User needs portable SQL for monthly or weekly logo and revenue retention matrices
- User wants to compare retention across acquisition channels, plans, or onboarding milestones
- User is preparing board/investor retention reporting or PMF validation

Do NOT use for:
- Defining company-wide GTM KPI trees and funnel ratios — use `gtm-metrics`
- Designing product event schemas and instrumentation — use `event-analytics`
- Managing live renewal playbooks and CS account saves — use `renewal-and-ndr-management`

## Authoritative Foundations

- **Brian Balfour — Retention Curves & PMF Flattening.** Establishes that a product has product-market fit only when the retention curve flattens parallel to the x-axis for a defined cohort; downward-sloping curves indicate structural value or activation failure.
- **Lenny Rachitsky — B2B SaaS Retention Benchmarks.** Provides empirical B2B SaaS retention bands (e.g., 6-month and 12-month logo and net dollar retention ranges by SMB vs. mid-market vs. enterprise) to calibrate whether a curve is healthy.
- **David Skok — SaaS Cohort Economics & Negative Churn.** Separates Logo Retention, GRR (capped at 100%, isolating contraction + churn), and NRR (including expansion) so expansion revenue never hides leaky logo churn.
- **dbt Semantic Layer — Metric Definition Standards.** Enforces explicit grain, anchor event, time spine, and denominator locking in SQL so finance, product, and RevOps compute identical cohort numbers.

## Step-by-Step Process

### Phase 1: Lock Cohort Grain & Metric Definitions

1. Define the **Anchor Event** (e.g., `first_paid_invoice_month` for revenue cohorts or `workspace_created_week` for product engagement cohorts).
2. Lock **Interval** (`week` for PLG activation, `month` for B2B subscription) and **Denominator** (cohort size `N_0` or starting MRR `MRR_0` fixed at period `0`).
3. Separate **Logo Retention** (`active_accounts_t / accounts_0`), **GRR** (`(MRR_0 - churn - contraction) / MRR_0`), and **NRR** (`MRR_t / MRR_0`).

### Phase 2: Write Portable Warehouse SQL

1. Build a `cohort_base` CTE assigning each account its `cohort_period` and `starting_mrr`.
2. Join against a `monthly_activity` (or `monthly_mrr`) CTE using `period_number` (`DATE_DIFF` / `DATEDIFF` / `EXTRACT` documented per dialect).
3. Aggregate by `cohort_period` and `period_number` with `GROUP BY` so the output feeds directly into a triangular cohort matrix.

### Phase 3: Populate Cohort Matrix & Segment Comparison

1. Compute M0, M1, M3, M6, M12 values for Logo %, GRR %, and NRR %.
2. Slice the same cohorts by **Segment** (e.g., ICP Tier, Acquisition Channel, Activated vs. Non-Activated in Week 1) to isolate where retention diverges.

### Phase 4: Diagnose Curve Shape & Prescribe Actions

Classify each curve:
- **Steep M0->M2 drop, then flat:** Onboarding / time-to-value problem; fix activation.
- **Continuous downward slope (no asymptote):** Missing habit loop or poor ICP fit; fix targeting/core product value.
- **Flat Logo, Rising NRR (>110%):** Healthy negative-churn engine; scale acquisition in that segment.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Cohort Definition Specification
2. Warehouse-Native SQL Query (`SELECT` + `FROM` + `GROUP BY`)
3. Cohort Retention Matrix
4. Segment Comparison Table
5. Curve-Flattening Diagnosis & Actions
6. Quality Check

## Quality Check

- [ ] Anchor event, interval, and denominator rules are locked for Logo, GRR, and NRR
- [ ] SQL query is runnable/portable and includes `SELECT`, `FROM`, and `GROUP BY`
- [ ] Cohort matrix includes >=3 cohorts across multiple time horizons (M0–M12)
- [ ] Segment comparison isolates >=2 distinct slices (e.g., channel, tier, or activation)
- [ ] Curve-flattening diagnosis ties observed drop-offs to concrete product/GTM actions

## Common Pitfalls

1. **Letting expansion mask logo churn.** Reporting only NRR hides a 40% SMB logo bleed. *Fix:* Always report Logo Retention, GRR, and NRR side by side.
2. **Changing cohort denominators.** Filtering out later-churned accounts inflates retention. *Fix:* Lock `cohort_size` and `starting_mrr` at `period_number = 0`.
3. **Mixing calendar months with cohort age.** Calendar-month churn shifts with signup volume. *Fix:* Always index by `period_number` (M0, M1, M2...).

## Execution Artifacts

- `references/framework-notes.md` — Methodologies from Brian Balfour, Lenny Rachitsky, David Skok, and dbt Semantic Layer
- `templates/output-template.md` — Structured cohort specification, SQL, matrix, and diagnosis template
- `scripts/check-output.py` — Validator enforcing SQL query structure, cohort matrix, segment comparison, and Logo/NRR/GRR coverage

## Related Skills

- **gtm-metrics**: Full-funnel KPI definitions and unit economics
- **event-analytics**: Instrumenting the activation and usage events behind cohort queries
- **renewal-and-ndr-management**: Operational playbooks to lift GRR and NRR
- **churn-prediction**: Leading-indicator risk scoring before renewal
