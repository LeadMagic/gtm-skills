# Hubspot Setup — Framework Notes

Operational reference for `hubspot-setup` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **HubSpot Knowledge Base — Lifecycle stages** — Define entry criteria for each lifecycle stage and let stages move forward only, so funnel reporting stays trustworthy.
- **HubSpot Academy — CRM setup** — Configure objects, associations, properties, and pipelines before importing data or building workflows.
- **Winning by Design — Revenue Architecture** — Bowtie lifecycle model — align sales, marketing, and CS on stage-based outcomes.

## Process & Threshold Guardrails

- **Phase 1: CRM Foundation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Marketing Hub**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Sales Hub**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Reporting**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Enrichment Integration**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **No stage criteria.** "We think they're an MQL" creates chaos. Define hard
2. **Too many required fields.** Reps skip CRM updates when every field is
3. **Two-way sync with enrichment.** Clay-enriched data should flow to HubSpot,
4. **Default HubSpot lifecycle stages.** Customize stages to your business.
5. **No data hygiene cadence.** Quarterly: deduplicate contacts, re-verify

## Artifact Quality Criteria

- [ ] Lifecycle stages defined with clear advancement criteria
- [ ] Deal pipelines configured with required fields per stage
- [ ] Lead scoring model active (fit + engagement)
- [ ] Enrichment integration: one-direction push from Clay to HubSpot
- [ ] Dashboards built for all three functions (sales, marketing, revops)
- [ ] Data quality: no duplicate contacts, no missing required fields

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
