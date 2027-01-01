-- Read-only Google Ads Offline Conversion Import (OCI) export query
-- Compatible with ANSI SQL / SQLite / Snowflake / BigQuery patterns
SELECT
    l.gclid AS google_click_id,
    CASE
        WHEN o.stage = 'Closed Won' THEN 'CRM_Closed_Won'
        ELSE 'CRM_SQL_Qualified'
    END AS conversion_name,
    COALESCE(o.closed_won_at, o.sql_qualified_at) AS conversion_time_utc,
    CASE
        WHEN o.stage = 'Closed Won' THEN ROUND(o.arr_usd, 2)
        ELSE ROUND(o.arr_usd * 0.22, 2)
    END AS conversion_value,
    'USD' AS currency_code
FROM crm_leads AS l
INNER JOIN crm_opportunities AS o
    ON l.lead_id = o.primary_lead_id
WHERE l.gclid IS NOT NULL
  AND TRIM(l.gclid) <> ''
  AND o.sql_qualified_at IS NOT NULL
  AND JULIANDAY(COALESCE(o.closed_won_at, o.sql_qualified_at)) - JULIANDAY(l.ad_click_at) <= 90
ORDER BY conversion_time_utc DESC;
