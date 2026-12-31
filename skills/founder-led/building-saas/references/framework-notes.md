# Building Saas — Framework Notes

Operational reference for `building-saas` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **David Skok (Matrix Partners)** — SaaS metrics and unit economics. LTV:CAC
ratios by stage, CAC payback benchmarks, Magic Number.
- **SaaStr (Jason Lemkin)** — ARR stages and hiring triggers. Founder must
personally close 10-20 deals before first sales hire.
- **Winning by Design GTM Index** — 1-10 scoring across 6 models to assess
revenue system maturity.

## Process & Threshold Guardrails

- **Phase 1: $0-10K MRR — Validation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: $10-100K MRR — Repeatability**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: $100K-2M ARR — Growth**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: $2-10M ARR — Scale**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Overbuilding before validation.** Spending 6 months on architecture before
2. **Free tier without conversion path.** Freemium with 5% conversion means
3. **Hiring VP Sales before $2M ARR.** 70% failure rate. Founder-led sales
4. **Enterprise features too early.** SSO, audit logs, and SOC2 matter when
5. **No unit economics tracking.** CAC, LTV, churn, payback period. If you

## Artifact Quality Criteria

- [ ] All required sections are complete
- [ ] Output matches the user's stated need
- [ ] Named frameworks are cited for key recommendations
- [ ] No vague claims — every recommendation has a specific action
- [ ] Deliverable is ready for operational use, not just conceptual

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
