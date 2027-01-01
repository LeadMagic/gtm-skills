-- Read-only Meta Conversions API (CAPI) Offline Conversion export query
-- Compatible with ANSI SQL / SQLite / Snowflake / BigQuery
SELECT
    o.opportunity_id AS event_id,
    CASE
        WHEN o.stage = 'Closed Won' THEN 'CRM_Closed_Won'
        ELSE 'CRM_SQL_Qualified'
    END AS event_name,
    COALESCE(o.closed_won_at, o.sql_qualified_at) AS event_time_utc,
    'system_generated' AS action_source,
    LOWER(TRIM(l.email_sha256)) AS em,
    LOWER(TRIM(l.phone_sha256)) AS ph,
    l.fbp_cookie AS fbp,
    l.fbc_click_id AS fbc,
    l.lead_id AS external_id,
    CASE
        WHEN o.stage = 'Closed Won' THEN ROUND(o.arr_usd, 2)
        ELSE ROUND(o.arr_usd * 0.20, 2)
    END AS value,
    'USD' AS currency
FROM crm_leads AS l
INNER JOIN crm_opportunities AS o
    ON l.lead_id = o.primary_lead_id
WHERE o.sql_qualified_at IS NOT NULL
  AND (l.fbp_cookie IS NOT NULL OR l.fbc_click_id IS NOT NULL OR l.email_sha256 IS NOT NULL)
ORDER BY event_time_utc DESC;
