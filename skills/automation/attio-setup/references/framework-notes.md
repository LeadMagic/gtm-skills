# Attio Setup — Framework Notes

Operational reference for `attio-setup` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Attio Help Center — Objects, lists, and attributes** — Model standard and custom objects and their attributes before importing; use lists for pipelines and workflows rather than duplicating records.
- **Attio — Workflows** — Automate record-change triggers such as enrichment on create, owner assignment, and stage-based tasks inside the CRM.
- **Winning by Design — Revenue Architecture** — Bowtie lifecycle model — align sales, marketing, and CS on stage-based outcomes.

## Process & Threshold Guardrails

- **Phase 1: Object Model**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Lists and Views**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Workflows**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Enrichment Integration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Collaboration**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Over-building objects.** Start with Companies, People, Deals. Add custom
2. **No lists.** Lists are Attio's superpower. Without them, it's just a
3. **HubSpot migration without cleanup.** Moving bad data to Attio is just
4. **API-first without API use.** Attio's API is the differentiator. Use it

## Artifact Quality Criteria

- [ ] Object model: Companies, People, Deals configured with custom attributes
- [ ] Key Lists created (ICP companies, stalled deals, unverified contacts)
- [ ] Workflows automating repetitive tasks
- [ ] Enrichment integration via webhooks active
- [ ] Team views shared and adopted

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
