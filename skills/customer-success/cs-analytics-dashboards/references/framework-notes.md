# Cs Analytics Dashboards — Framework Notes

Operational reference for `cs-analytics-dashboards` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Gainsight** — Customer Health Score Framework
- **Totango** — Customer Success Maturity Model
- **Bain & Company** — NPS (Net Promoter System, Fred Reichheld)
- **CustomerGauge** — Account Experience (B2B NPS)
- **David Skok — SaaS Churn Analysis** — SaaS metrics — CAC payback, LTV/CAC, unit economics by stage.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the cs-analytics-dashboards deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Health score without action.** "Customer is at 38" without "here's the
2. **Too many survey questions.** NPS + CSAT + CES + onboarding survey +
3. **Composite health score hiding problems.** Average 75 looks healthy but
4. **Detractors without follow-up.** NPS Detractor without personal outreach
5. **Measuring activity instead of outcomes.** "# of QBRs completed" is an
6. **Champion churn undetected.** Your champion leaves the company and you

## Artifact Quality Criteria

- [ ] Output matches the user's stated request
- [ ] Named frameworks or sources are reflected in the recommendation
- [ ] The deliverable is specific enough for an agent to execute
- [ ] Any assumptions, risks, or dependencies are explicit
- [ ] No unsupported claims, invented facts, or private/internal references are included

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/activation-playbook.md` | Domain reference material |
| Deep-dive reference | `references/lifecycle-metrics-by-stage.md` | Domain reference material |
