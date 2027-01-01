-- Read-only MRR/ARR Revenue Bridge & Cohort Churn Forensics Query (ANSI / SQLite compatible)
WITH cohort_base AS (
    SELECT
        account_id,
        cohort_channel,
        discount_band,
        onboarding_cohort,
        contract_term,
        begin_arr,
        expansion_arr,
        contraction_arr,
        churn_arr,
        (begin_arr + expansion_arr - contraction_arr - churn_arr) AS computed_end_arr,
        normalized_root_cause,
        is_voluntary,
        is_avoidable
    FROM churn_cohort_ledger
)
SELECT
    cohort_channel,
    COUNT(*) AS starting_logos,
    SUM(CASE WHEN churn_arr > 0 THEN 1 ELSE 0 END) AS churned_logos,
    SUM(begin_arr) AS total_begin_arr,
    SUM(expansion_arr) AS total_expansion_arr,
    SUM(contraction_arr) AS total_contraction_arr,
    SUM(churn_arr) AS total_churn_arr,
    SUM(computed_end_arr) AS total_end_arr,
    ROUND(((SUM(begin_arr) - SUM(contraction_arr) - SUM(churn_arr)) * 100.0) / NULLIF(SUM(begin_arr), 0), 2) AS grr_pct,
    ROUND((SUM(computed_end_arr) * 100.0) / NULLIF(SUM(begin_arr), 0), 2) AS nrr_pct
FROM cohort_base
GROUP BY cohort_channel
ORDER BY total_churn_arr DESC;
