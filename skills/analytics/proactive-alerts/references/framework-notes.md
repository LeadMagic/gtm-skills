# Proactive Alerts — Framework Notes

Operational reference for `proactive-alerts` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

Alert design draws from UnifiedPipeline's deal risk scoring methodology
(transparent scores, daily briefings), SyncGTM's 15+ signal monitoring
system, and Alysio's pipeline risk detection layer (engagement, sentiment,
velocity, and qualification signals).

## Process & Threshold Guardrails

- **Phase 1: Alert Categories**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Alert Configuration by Role**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Routing and Delivery**: Follow the phase sequence and verify inputs before advancing.
- 1. **Real-time / Urgent** → Slack DM or dedicated #pipeline-alerts channel
- 2. **Daily briefing** → Scheduled message at 7am with ranked risk list
- 3. **Weekly digest** → Summary of all alerts, trends, and actions taken
- 4. **Escalation** → If alert acknowledged but no action in 24 hours → manager notified
- **Phase 4: Alert Fatigue Prevention**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Alerting on everything.** A Slack channel with 50 alerts/day becomes
2. **No owner.** An alert that goes to a channel with no named owner gets
3. **Alerting without context.** "Deal X stalled" without "it's been in Demo
4. **Same alert for everyone.** An SDR doesn't need CRO-level pipeline alerts.
5. **No alert audit.** Alerts that were urgent 6 months ago may be noise now.

## Artifact Quality Criteria

- [ ] Alert catalog covers pipeline risk, buying signals, positive signals, operational, and forecast
- [ ] Every alert has a defined owner and SLA for response
- [ ] Routing rules documented (who gets what, when)
- [ ] Alert fatigue thresholds set (max per person, per day, per channel)
- [ ] Daily briefing template created
- [ ] Monthly alert audit cadence established

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
