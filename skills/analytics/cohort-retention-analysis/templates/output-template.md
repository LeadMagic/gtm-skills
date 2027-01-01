# Cohort Retention Analysis: [Company or Product]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Warehouse Dialect:** [Snowflake / BigQuery / Postgres]

## Cohort Definition Specification

- **Anchor Event:** [e.g., First Paid Invoice Month (`first_paid_month`)]
- **Interval:** [Monthly / Weekly]
- **Logo Retention Definition:** [Active paying accounts in period t / Starting cohort accounts at period 0]
- **GRR Definition:** [(Starting MRR - Churn - Contraction) / Starting MRR, capped at 100%]
- **NRR Definition:** [Total cohort MRR in period t / Starting cohort MRR at period 0]

## Warehouse-Native SQL Query

```sql
WITH cohort_base AS (
  SELECT
    account_id,
    DATE_TRUNC('month', MIN(billing_month)) AS cohort_month
  FROM analytics.fct_monthly_mrr
  WHERE mrr_usd > 0
  GROUP BY 1
),
cohort_sizes AS (
  SELECT
    b.cohort_month,
    COUNT(DISTINCT b.account_id) AS starting_accounts,
    SUM(m.mrr_usd) AS starting_mrr
  FROM cohort_base b
  JOIN analytics.fct_monthly_mrr m
    ON b.account_id = m.account_id
   AND b.cohort_month = DATE_TRUNC('month', m.billing_month)
  GROUP BY 1
),
cohort_activity AS (
  SELECT
    b.cohort_month,
    (EXTRACT(YEAR FROM m.billing_month) - EXTRACT(YEAR FROM b.cohort_month)) * 12
      + (EXTRACT(MONTH FROM m.billing_month) - EXTRACT(MONTH FROM b.cohort_month)) AS period_number,
    COUNT(DISTINCT CASE WHEN m.mrr_usd > 0 THEN m.account_id END) AS active_accounts,
    SUM(m.mrr_usd) AS current_mrr
  FROM cohort_base b
  JOIN analytics.fct_monthly_mrr m
    ON b.account_id = m.account_id
  GROUP BY 1, 2
)
SELECT
  a.cohort_month,
  s.starting_accounts,
  s.starting_mrr,
  a.period_number,
  ROUND(100.0 * a.active_accounts / NULLIF(s.starting_accounts, 0), 1) AS logo_retention_pct,
  ROUND(100.0 * a.current_mrr / NULLIF(s.starting_mrr, 0), 1) AS nrr_pct
FROM cohort_activity a
JOIN cohort_sizes s
  ON a.cohort_month = s.cohort_month
WHERE a.period_number >= 0
GROUP BY 1, 2, 3, 4, 5, 6
ORDER BY 1, 4;
```

## Cohort Retention Matrix

| Cohort | Starting Accounts | Starting MRR | M0 | M1 Logo / NRR | M3 Logo / NRR | M6 Logo / NRR | M12 GRR / NRR |
|---|---|---|---|---|---|---|---|
| [2025-01] | [N] | [$MRR] | 100% | [XX% / XX%] | [XX% / XX%] | [XX% / XX%] | [XX% / XX%] |
| [2025-04] | [N] | [$MRR] | 100% | [XX% / XX%] | [XX% / XX%] | [XX% / XX%] | [—] |
| [2025-07] | [N] | [$MRR] | 100% | [XX% / XX%] | [XX% / XX%] | [—] | [—] |

## Segment Comparison Table

| Segment Slice | Cohort Size | M1 Logo % | M6 Logo % | M6 GRR % | M6 NRR % | Curve Shape |
|---|---|---|---|---|---|---|
| [Segment A — e.g., Activated in Week 1] | [N] | [XX%] | [XX%] | [XX%] | [XX%] | [Flattens at M3] |
| [Segment B — e.g., Not Activated] | [N] | [XX%] | [XX%] | [XX%] | [XX%] | [Continuous decline] |

## Curve-Flattening Diagnosis & Actions

- **Where the Curve Drops:** [Identify M0-M2 vs. M3-M6 inflection and gap vs. Lenny Rachitsky benchmarks]
- **Root Cause Hypothesis:** [Activation bottleneck, ICP mismatch, or packaging/expansion gap]
- **Prioritized Actions:** [Concrete onboarding, product, or CS interventions with owner and target metric]

## Quality Check

- [ ] Anchor event, interval, and Logo/GRR/NRR denominators are explicitly locked
- [ ] SQL query compiles with `SELECT`, `FROM`, and `GROUP BY`
- [ ] Matrix separates Logo Retention, GRR, and NRR across >=3 cohorts
- [ ] Segment comparison isolates >=2 actionable cohorts with curve-flattening actions
