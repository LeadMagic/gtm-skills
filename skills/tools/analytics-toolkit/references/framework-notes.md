# Analytics Toolkit — Framework Notes

Operational reference for `analytics-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Segment** — CDP with 400+ destinations
- **Amplitude** — Product analytics, behavioral cohorts, experiment
- **PostHog** — Open-source analytics, session recording, feature flags
- **Mixpanel** — Event-based product analytics
- **GA4** — Google Analytics for web + app

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the analytics-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Direct-to-tool without CDP.** Send events directly to Amplitude + GA4 +
2. **No server-side tracking.** Ad blockers kill client-side. Critical events
3. **Multiple 'source of truth' tools.** Marketing trusts GA4. Product trusts

## Artifact Quality Criteria

- [ ] All required sections complete
- [ ] Output matches the user's stated need
- [ ] No vague or unsupported claims
- [ ] Frameworks cited where applicable

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/analytics-stack-by-stage.md` | Domain reference material |
