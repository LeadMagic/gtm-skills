# SLA Management — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of ITIL 4 Service Level Management, Zendesk SLA Policy Design, Intercom Business Hours SLAs, and HDI Support Center standards.

## 1. Tiered SLA Matrix (First Response & Resolution)

SLAs must align with customer ARR tier, severity, and **configured business hours** (24/7 for P1 outages; local business hours for P3/P4):

| Priority / Severity | Definition | Enterprise (`>$50K ARR`) FRT | Growth / Pro FRT | Target Resolution / Update Cadence |
|---|---|---|---|---|
| **P1 — Urgent / Outage** | Production down, data loss, security incident | `<= 15 min` (24/7) | `<= 1 hour` (24/7) | `<= 4 hours` resolution; hourly status updates |
| **P2 — High** | Core workflow degraded, no workaround | `<= 1 hour` | `<= 4 hours` | `<= 1 business day` |
| **P3 — Normal** | Non-blocking bug, feature question | `<= 4 business hrs` | `<= 1 business day` | `<= 3 business days` |
| **P4 — Low** | Cosmetic UI, enhancement request | `<= 1 business day` | `<= 2 business days` | `<= 5 business days` |

## 2. ITIL 4 & Operational Pause Rules

- **Clock-Pause Hygiene:** Pause the **Resolution SLA** clock only when status is explicitly `Pending Customer` (waiting on customer logs/repro) or outside contracted business hours. Never pause **First Response Time (FRT)** with an automated auto-responder—human or verified AI-resolution acknowledgment only.
- **Breach Warning Escalation:** Trigger automated Slack/pager alerts at **75% SLA elapsed** (Yellow) and **90% SLA elapsed** (Red) to the queue lead so breaches are prevented before expiry.

## 3. SLA Health Benchmarks & Anti-Patterns

- **Target Attainment Floor:** Maintain `>= 95%` SLA attainment on P1/P2 and `>= 90%` on P3/P4.
- **Anti-Pattern ("Cherry-Picking"):** Reps grabbing easy P4 tickets to hit volume quotas while P2 tickets age toward breach. *Fix:* Route queues strictly by **Next SLA Breach Timestamp** ascending.

## Operational Audit & Execution Checklist (`sla-management`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**ITIL 4** — Service Level Management practice; **Zendesk** — SLA Policy Design Guide; **Intercom** — SLA and Business Hours Configuration) and hands off cleanly to `support-tool-stack, cs-playbooks, headless-support, cs-analytics-dashboards, customer-onboarding` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
