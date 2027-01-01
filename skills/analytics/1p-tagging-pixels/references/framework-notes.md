# 1P Tagging & Analytics — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Google Tag Manager server-side tagging, Meta Conversions API (CAPI), Google Ads Enhanced Conversions, and Google Consent Mode v2.

## 1. Client-Side vs. Server-Side Tagging Architecture

| Dimension | Client-Side GTM | Server-Side GTM (sGTM) | Operational Threshold / Rule |
|---|---|---|---|
| **Data Control & PII** | Browser exposes pixels & payloads directly | Server container strips/hashes PII before forwarding | Hash `email`/`phone` with SHA-256 lowercase trimmed prior to dispatch |
| **Ad-Blocker & ITP Resilience** | 15%–35% signal loss on Safari/ad-blockers | First-party subdomain (`metrics.example.com`) extends cookie TTL | Always map sGTM to a first-party CNAME (`A`/`AAAA` or Cloudflare proxy) |
| **Page Performance** | Multiple third-party JS scripts hurt LCP/INP | Single first-party stream fans out server-side | Keep total client-side tag blocking `< 50 ms` |

## 2. Deduplication & Event Match Quality (Meta CAPI + Google Enhanced Conversions)

When running browser pixels alongside server-side APIs (Meta CAPI / Google Enhanced Conversions), **identical `event_id` deduplication is mandatory** to prevent 2x conversion inflation:

| Platform | Required Deduplication Key | Match Quality Target | Critical Failure Mode |
|---|---|---|---|
| **Meta CAPI** | `event_name` + `event_id` (UUID shared by Pixel & CAPI) | Event Match Quality `>= 7.5 / 10` | Missing `event_id` doubles reported purchases/leads |
| **Google Ads Enhanced Conversions** | `transaction_id` / `order_id` + SHA-256 `email` | Coverage `>= 85%` of conversions | Hashing un-normalized email (uppercase/whitespace) breaks match |
| **GA4 Measurement Protocol** | `client_id` + `session_id` | Session stitching `>= 95%` | Missing `session_id` creates `(not set)` / Direct orphan sessions |

## 3. Google Consent Mode v2 Guardrails

EEA/UK traffic requires explicit Consent Mode v2 signals before firing advertising storage tags:

| Consent Signal | Scope | Default (Pre-Banner) | Post-Accept Behavior |
|---|---|---|---|
| `ad_storage` | Advertising cookies | `denied` | `granted` (unlocks remarketing & click-ID cookies) |
| `analytics_storage` | GA4 measurement cookies | `denied` | `granted` |
| `ad_user_data` | Sending user data to Google Ads | `denied` | `granted` (required for Enhanced Conversions) |
| `ad_personalization` | Remarketing / audience lists | `denied` | `granted` |

**Anti-Pattern:** Firing CAPI or Enhanced Conversions for `denied` consent users without honoring `gcs`/`gcd` consent flags—this violates GDPR/DMA terms and risks ad-account suspension.
