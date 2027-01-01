# API Enrichment — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of REST API idempotency/retry standards, DAMA-DMBOK data quality dimensions, and async webhook patterns.

## 1. Idempotency, Rate Limits & Retry Contracts

Enrichment pipelines must survive partial failures and 429/5xx responses without creating duplicate CRM records or double-billing credits:

| Pattern | Implementation Standard | Failure Mode Prevented |
|---|---|---|
| **Idempotency Key** | Hash of `(canonical_record_id + provider + enrichment_version + 30d_bucket)` | Duplicate credit spend on job retries |
| **Exponential Backoff + Jitter** | Base `1s`, factor `2x`, max `64s`, max `5` retries on `429`/`502`/`503` | Thundering-herd API lockouts |
| **Circuit Breaker** | Trip after `5` consecutive `5xx` or `401`/`402` errors; alert `#revops-alerts` | Silent overnight batch failure |
| **Batch Chunking** | `50 – 100` records per bulk request with `<= 80%` of vendor RPS ceiling | Timeout & memory exhaustion |

## 2. DAMA-DMBOK Field-Level Freshness & Source Priority

Never let a stale aggregator overwrite a fresher or human-verified CRM field:

| Priority Tier | Source Type | TTL (Freshness Window) | Overwrite Rule |
|---|---|---|---|
| **Tier 1 (Locked)** | Human-verified AE/CSM edit or signed contract | `365 days` | Never overwrite automatically |
| **Tier 2 (Primary)** | Direct B2B email/profile waterfall (e.g., LeadMagic) | `90 days` | Overwrites Tier 3 or blank fields only |
| **Tier 3 (Fallback)** | Secondary firmographic/scrape provider | `180 days` | Fill-if-blank only (`COALESCE` pattern) |

**Stamp every enriched field** with `<field>_source` and `<field>_updated_at` (ISO-8601) so downstream routing knows when to re-verify.

## 3. Async Webhook Verification & Security

- Verify HMAC-SHA256 webhook signatures on every callback before parsing JSON.
- Deduplicate webhook deliveries via `delivery_id` stored in a short-TTL cache (`>= 24 hours`).
- Process payloads asynchronously via a queue worker (`202 Accepted` in `< 200 ms`) so CRM rate limits never cause webhook timeouts.
