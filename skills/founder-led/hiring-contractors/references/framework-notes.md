# Hiring Contractors — Framework Notes

Operational reference for `hiring-contractors` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **IRS — Independent contractor or employee (common-law rules)** — Classify workers by behavioral control, financial control, and the relationship; misclassification creates tax liability.
- **California AB5 — ABC test** — California presumes employment unless all three ABC conditions are met; check state rules before engaging a contractor.
- **Deel — International contractor agreements** — Use localized contracts and compliant payments for cross-border contractors, including IP assignment.

## Process & Threshold Guardrails

- **Phase 1: When to Use Contractors**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Where to Find Them**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Rate Benchmarks (2026)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Engagement Structure**: Follow the phase sequence and verify inputs before advancing.
- 1. Scope of work — specific deliverables, not vague descriptions
- 2. Timeline — start date, milestones, completion date
- 3. Payment terms — hourly or fixed-price, payment schedule
- 4. IP assignment — contractor assigns all work product to your company. THIS
- **Phase 5: Management Practices**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **No IP assignment clause.** The most expensive mistake. Without it, the
2. **Vague scope.** "Improve the app" is not a scope. "Add single sign-on via
3. **Hiring the cheapest option.** A $15/hr contractor who takes 4x as long
4. **No code review.** Contractor code without review becomes technical debt
5. **Treating contractors like employees.** They have other clients. They don't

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
