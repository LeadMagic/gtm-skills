# Integration Partnerships — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Bob Moore's *Ecosystem-Led Growth*, Salesforce AppExchange & HubSpot App Marketplace listing standards, and Jay McBain's (Canalys) ecosystem influence model.

## 1. Integration Business Case & Tiering

Engineering bandwidth is scarce—never build a deep native integration on a vague "maybe we'll co-market" promise. Score every candidate integration across **Joint Customer Demand** and **Marketplace Pull**:

| Tier | Trigger Criteria | Build Scope | GTM Launch Requirement |
|---|---|---|---|
| **Tier 1 — Native Strategic** | `>= 20%` of ICP uses partner + mutual exec sponsor | Bi-directional OAuth sync + webhooks + marketplace app | Joint GTM launch, Crossbeam mapping, AE enablement |
| **Tier 2 — Standard Connector** | `5% – 19%` ICP overlap | One-way webhook or iPaaS (n8n/Zapier) template | Docs page + help-center guide + launch blog |
| **Tier 3 — API / Community** | `< 5%` overlap | Public REST API / docs only | Self-serve developer docs |

## 2. Marketplace Listing Readiness (AppExchange / HubSpot)

- **AppExchange / HubSpot Checklist:** Dedicated OAuth 2.0 flow, scoped least-privilege permissions, automated health/error alerts, security review (`SOC2`/pen-test for AppExchange), `3–5` annotated product screenshots, and `>= 5` verified customer reviews within 60 days of listing.
- **Retention Impact:** Track **90-day & 12-month NRR delta** between accounts using `>= 1` core integration vs. standalone accounts (target lift: `+8 pp to +15 pp` NRR).

## 3. Co-Sell Activation Post-Launch

An integration shipped without AE enablement gathers dust. Within 14 days of launch, ship a **1-page Better Together Battlecard**, run a 20-minute joint AE lunch-and-learn, and map overlapping open pipeline via Crossbeam.

## Operational Audit & Execution Checklist (`integration-partnerships`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Bob Moore — Ecosystem-Led Growth** — Prioritize integration partners by customer overlap and co-sell potential, not logo size.; **Salesforce AppExchange and HubSpot App Marketplace — Listing requirements** — Plan the security review, listing assets, and certification steps into the launch timeline.; **Jay McBain (Canalys) — Partner ecosystem influence** — Integrations extend the influence of every partner who recommends the tool; brief partner teams, not only customers.) and hands off cleanly to `partnership-strategy, co-marketing, leadmagic-integrations, api-enrichment, sales-enablement,` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
