# Crm Integration — Framework Notes

Operational reference for `crm-integration` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### Winning by Design — Bowtie Model
CRM design should cover the full bowtie: acquisition, conversion, retention, expansion, and advocacy. Most teams only model pipeline and ignore post-sale stages.
### HubSpot — Lifecycle Stage Model
HubSpot's lifecycle model is useful for SMB and mid-market teams because it connects marketing, sales, and CS handoffs with clear stage definitions.
### Salesforce — Opportunity and Object Architecture
Salesforce works best when object relationships, required fields, and automation rules are designed before admins start customizing pages.
### Attio — Programmable CRM Model
Attio's flexible object model works well for teams that need relationship intelligence, custom objects, and lightweight GTM workflows without Salesforce overhead.

## Process & Threshold Guardrails

- **Phase 1: Define Source-of-Truth Rules**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Build Lifecycle Stages**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Design Deal Stages**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Integrate Enrichment**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Reporting and Governance**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Two-way sync everywhere.** Creates conflicts and loops. Fix: define read/write ownership per tool.
2. **Too many required fields.** Reps stop updating CRM. Fix: require only fields needed for the next stage.
3. **No stage exit criteria.** Pipeline becomes subjective. Fix: write objective exit rules.
4. **CRM as the process.** Tools do not create process. Fix: define process first, configure second.
5. **No data freshness.** Old enriched fields linger forever. Fix: source and timestamp every enrichment field.
6. **No lost reason taxonomy.** Closed-lost learning disappears. Fix: standardized lost reasons with notes.

## Artifact Quality Criteria

- [ ] Every stage has entry and exit criteria
- [ ] Field ownership is defined
- [ ] Enrichment cannot overwrite human-owned fields silently
- [ ] Required fields are minimal enough reps will use them
- [ ] CRM supports marketing, sales, and CS handoffs
- [ ] Dashboards cover funnel, pipeline, stage aging, and data quality

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
