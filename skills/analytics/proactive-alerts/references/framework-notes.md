# Proactive Alerts — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of UnifiedPipeline risk scoring, SyncGTM signal monitoring, and Alysio pipeline risk detection.

## 1. Alert Severity & Anti-Fatigue Thresholds

Proactive alerts fail when every minor CRM edit pings `#sales-alerts`. Enforce strict **signal-to-noise** thresholds and routing SLAs:

| Alert Category | Trigger Condition | Severity | Target Channel | SLA |
|---|---|---|---|---|
| **Deal Stall** | Stage age `> 1.5x` segment median OR `> 10` days with 0 logged activity | High | Slack DM to AE + Manager | Same business day |
| **Forecast Slip** | Close date pushed `>= 14` days OR amount cut `> 20%` on Commit deal | Critical | `#deal-desk` + CRO digest | `< 4 hours` |
| **Champion Departure** | Economic buyer or champion job change detected (`detect_job_change`) | Critical | Slack DM to AE + CSM | `< 24 hours` |
| **Buying Signal Surge** | Target account funding, `>= 3` ICP job posts, or pricing-page spike | High | `#outbound-signals` + CRM task | `< 2 hours` |
| **Deliverability / Bounce** | Domain bounce rate `> 2.5%` or spam rate `> 0.1%` | Critical | `#revops-alerts` | Immediate pause |

## 2. Composite Deal Risk Scoring (UnifiedPipeline / Alysio)

Score open opportunities `0–100` weekly using four weighted risk pillars:
- **Engagement (30%):** Days since last two-way email/call; multithreading count (`< 2` contacts in Stage 3+ = risk).
- **Qualification (30%):** Missing Economic Buyer, Metrics, or Next Step date in CRM.
- **Velocity (25%):** Stage duration vs. historical won-deal median.
- **Sentiment (15%):** Competitor mention or pricing pushback in call transcripts.

**Fatigue Cap:** Limit non-critical Slack alerts per rep to `<= 3` DMs/day; batch medium-urgency updates into a single **8:30 AM Daily Briefing**.

## Operational Audit & Execution Checklist (`proactive-alerts`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to UnifiedPipeline Risk Scoring, SyncGTM Signal Monitoring, Alysio Pipeline Risk Detection rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (Set up pipeline alerts; Notify me when a deal stalls; Alert the team on buying signals) and hands off cleanly to `signal-scoring, pipeline-management, deliverability-monitoring, gtm-metrics` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
