# Leadmagic Integrations — Framework Notes

Operational reference for `leadmagic-integrations` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **LeadMagic docs — Integrations** — Use the native integrations where they exist before building custom API glue.
- **Zapier and Make — Trigger/action automation** — Build trigger → enrich → write-back flows with error paths and rate-limit-aware scheduling.
- **Salesforce — Duplicate and matching rules** — Match on email and domain before writing enriched records back so enrichment never creates duplicates.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the leadmagic-integrations deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Two-way sync conflicts.** Push from enrichment TO CRM, not both directions.
2. **No verification before send.** Platform integration handles data movement.
3. **Not using webhooks for real-time.** Batch processing works for lists.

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
| Deep-dive reference | `references/gtm-experts-outbound-index.md` | Domain reference material |
| Deep-dive reference | `references/integration-checklist.md` | Domain reference material |
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
| Deep-dive reference | `references/waterfall-column-spec.md` | Domain reference material |
