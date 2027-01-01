-- Read-only LinkedIn CAPI Offline Conversion Sync export query
-- Compatible with ANSI SQL / SQLite / Snowflake / BigQuery
SELECT
    l.li_fat_id AS li_fat_id,
    LOWER(TRIM(l.email_sha256)) AS sha256_email,
    l.first_name AS first_name,
    l.last_name AS last_name,
    o.company_name AS company_name,
    CASE
        WHEN o.stage = 'Closed Won' THEN 'CRM_Closed_Won'
        ELSE 'CRM_SQL_Qualified'
    END AS conversion_event_name,
    COALESCE(o.closed_won_at, o.sql_qualified_at) AS conversion_occurred_at_utc,
    CASE
        WHEN o.stage = 'Closed Won' THEN ROUND(o.arr_usd, 2)
        ELSE ROUND(o.arr_usd * 0.20, 2)
    END AS conversion_value_usd,
    'USD' AS currency_code,
    o.opportunity_id AS event_id
FROM crm_leads AS l
INNER JOIN crm_opportunities AS o
    ON l.lead_id = o.primary_lead_id
WHERE (l.li_fat_id IS NOT NULL AND TRIM(l.li_fat_id) <> ''
       OR l.email_sha256 IS NOT NULL AND TRIM(l.email_sha256) <> '')
  AND o.sql_qualified_at IS NOT NULL
ORDER BY conversion_occurred_at_utc DESC;
