# Tracking Plan — Deliverable

## Context
- **Company / product:** Acme Analytics — Cloud BI
- **Owner:** Alex Chen
- **Date:** 2026-12-31

## Summary
Acme Analytics is standardizing event collection across Segment server-side and client-side SDKs.

## Core output
ANALYTICS TRACKING PLAN — Acme Analytics
CDP: Segment server-side and client-side SDKs.
Pixels: All marketing pixels are consent-gated via OneTrust.
UTM parameters: `utm_source`, `utm_medium`, `utm_campaign` enforced lowercase.

PLG FUNNEL METRICS:
| Stage | Current | Target |
|---|---|---|
| Visitor → Signup | 145.0% | 9.0% |
| Signup → Activation | 42.0% | 55.0% |

## Frameworks Applied
- **Segment — CDP and Tracking Plan spec**

## Quality check
- [x] Output matches the user's stated request

## Next steps
1. Audit Segment events.
