# Salesforce Setup — Framework Notes

Operational reference for `salesforce-setup` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Salesforce Architecture — Lead/Account/Contact/Opportunity** — Opportunity stages, forecasting categories, and RevOps object hygiene.
- **Marc Benioff** — Trust selling, land-and-expand, customer success in CRM
- **Force.com Platform** — Flows, validation, reporting

## Process & Threshold Guardrails

- **Phase 1: Object Model**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Opportunity Pipeline**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Lead Management**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Flows Automation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Reports and Dashboards**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: Enrichment Integration**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Over-customization before process.** Custom objects and fields without a
2. **No validation rules.** Close dates in the past, $0 opportunities, blank
3. **Process Builder instead of Flows.** Process Builder is deprecated.
4. **Lead assignment without enrichment.** Routing an unenriched lead means
5. **Report sprawl.** 50 reports nobody reads. Build 5-7 dashboards that

## Artifact Quality Criteria

- [ ] Object model: Lead → Account → Contact → Opportunity hierarchy configured
- [ ] Opportunity stages defined with required fields and validation rules
- [ ] Lead scoring and assignment rules active
- [ ] Key Flows automating repetitive tasks
- [ ] Dashboards for sales, revenue, and data quality
- [ ] Enrichment: one-direction push, never two-way sync

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
