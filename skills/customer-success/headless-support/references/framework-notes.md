# Headless Support — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Plain's API-first headless support & BYOAI architecture, Intercom Fin, Zendesk AI Agents, Ada, Forethought, and Amazon's Working Backwards deflection standard.

## 1. Headless Support Architecture vs. Legacy Ticketing

Headless support decouples the **support data & workflow API** from the customer-facing UI (in-app widget, Slack Connect, email, CLI, or custom portal):

| Layer | Legacy Ticketing | API-First Headless Support (e.g., Plain + MCP) |
|---|---|---|
| **Ingestion** | Email-centric forms creating static tickets | Unified event stream (in-app, Slack, Discord, email, API webhooks) |
| **Context Enrichment** | Rep manually checks Stripe/Admin/Logs | Real-time Customer Cards fetch plan tier, MRR, usage, and error logs inline |
| **AI & Automation** | Black-box vendor bot | BYOAI / MCP-connected agent with strict tool policies & human escalation |

## 2. Deflection Quality Guardrails (Amazon Working Backwards)

Deflection is only a win if **CSAT stays flat or rises**. Never trap users in a bot loop to inflate deflection metrics:

| Metric | Healthy Benchmark | Red Flag (Fix Immediately) |
|---|---|---|
| **True Resolution / Deflection Rate** | `35% – 55%` (L1 how-to & billing) | `> 70%` paired with rising repeat-contact rate (false deflection) |
| **Repeat Contact Rate (7-Day)** | `< 10%` | `> 18%` -> AI is closing unresolved threads |
| **AI-to-Human Handoff Latency** | `< 2` clicks / instant escalation on frustration | `>= 3` forced bot turns before showing human option |
| **Post-Resolution CSAT** | `>= 90%` | `> 5 pp` drop vs. human-only baseline |

## 3. Human-in-the-Loop & Data-Boundary Rules

- **Draft-First for Complex/Billing:** Use AI to generate internal summaries and draft replies (`addGeneratedReply`) for P1/P2 enterprise accounts; auto-send only on verified docs/how-to queries with confidence `>= 0.85`.
- **Zero Hallucinated SLAs/Refunds:** Restrict AI write-actions (refunds, account deletion, permission changes) behind deterministic policy checks and human approval.
