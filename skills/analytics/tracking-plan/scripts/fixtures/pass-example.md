# Tracking Plan — Deliverable

## Context
- **Company / product:** Acme Analytics — Cloud BI
- **Owner:** Alex Chen (Head of Data & RevOps)
- **Date:** 2026-12-31

## Summary
Acme Analytics is standardizing event collection across Segment server-side and client-side SDKs, gating all marketing pixels behind OneTrust consent, and enforcing lowercase UTM parameters validated via `utm-validator.py` to connect marketing touchpoints to PLG activation and Salesforce revenue.

## Core output

ANALYTICS TRACKING PLAN — Acme Analytics

Version: 2.1. Last Updated: 2026-12-31. Owner: Alex Chen

EVENT CATALOG: Notion Event Dictionary (64 events documented across Account, Usage, Activation, Revenue)

CDP: Segment

### Server-side SDK: Implemented (Node.js API + Go Billing Worker)
| Item | Detail |
|---|---|
| Critical Events | Signed Up, Workspace Created, Subscription Started, Invoice Paid |
| Identity Policy | `user_id` + `group_id`; zero PII in `track()` properties |

### Client-side SDK: Implemented (Analytics.js via first-party proxy)
| Item | Detail |
|---|---|
| Behavioral Events | Page Viewed, Dashboard Created, Query Executed |
| Ad-Blocker Mitigation | First-party CNAME `t.acme.example.com` |

DESTINATIONS:

| Tool | Purpose | Events | Status |
|---|---|---|---|
| Amplitude | Product analytics | All usage + account | Live |
| GA4 | Web analytics + ads | Page views, signups | Live |
| HubSpot | CRM | Account events | Live |
| Intercom | Messaging | Usage + milestones | Live |
| Data Warehouse | BI (Snowflake) | All events | Live |

PIXELS (consent-gated):

| Pixel | Purpose | Trigger | Status |
|---|---|---|---|
| Google Ads | Conversion tracking | Signed Up, CRM_SQL_Qualified (OCI) | Live (Consent-Gated) |
| LinkedIn Insight | Retargeting + CAPI | All pages (consent-gated) + CAPI | Live |
| Meta CAPI | Conversion API | Signed Up, CRM_SQL_Qualified (server-side) | Live |

ATTRIBUTION:

### Model: Multi-touch W-shaped (First-touch + Signup + SQL + Closed-Won)
| Item | Detail |
|---|---|
| Sample Campaign URL | `https://acme.example.com/demo?utm_source=linkedin&utm_medium=paid_social&utm_campaign=na_abm_tla_q1&utm_content=tla_01` |

### Tool: HubSpot + Snowflake Custom Multi-Touch
| Item | Detail |
|---|---|
| Self-Reported Field | Required "How did you hear about us?" on demo & signup |

### UTM parameters: Enforced via `utm_source`, `utm_medium`, `utm_campaign`
| Item | Detail |
|---|---|
| Governance Policy | Lowercase `[a-z0-9_.-]+`, no duplicates, validated by `scripts/utm-validator.py` |

PLG FUNNEL METRICS:

| Stage | Current | Target |
|---|---|---|
| Visitor → Signup | 6.5% | 9.0% |
| Signup → Activation | 42.0% | 55.0% |
| Activation → Paid | 4.8% | 7.0% |

GOVERNANCE:

### Review cadence: Monthly with Product, Marketing, and Data
| Item | Detail |
|---|---|
| Event Dictionary | Versioned in Git + Avo schema validation |

### Privacy: GDPR consent-gated pixels, zero PII in track(), 24-month retention
| Item | Detail |
|---|---|
| Deletion SLA | Automated user-deletion webhook within 72 hours |

## Frameworks Applied

- **Segment — Customer Data Platform (CDP) and Tracking Plan spec**
- **Amplitude — Product analytics and behavioral cohorts**
- **Google Analytics 4 (GA4) — Web analytics and conversions**
- **Elena Verna (Reforge/Amplitude) — PLG analytics models**
- **Brian Balfour (Reforge) — Growth models and tracking**

## Quality check

- [x] Output matches the user's stated request
- [x] Named frameworks or sources are reflected in the recommendation
- [x] The deliverable is specific enough for an agent to execute
- [x] Any assumptions, risks, or dependencies are explicit
- [x] No unsupported claims, invented facts, or private/internal references are included

## Next steps
1. Run `scripts/utm-validator.py assets/utm-spec-register.csv` in CI before every campaign launch.
2. Audit Segment Source Debugger for duplicate `Signed Up` events between GTM and server-side SDK.
3. Schedule monthly tracking-plan review with Product, Demand Gen, and RevOps.
