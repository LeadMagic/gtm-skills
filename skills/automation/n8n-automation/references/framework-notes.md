# N8N Automation — Framework Notes

Operational reference for `n8n-automation` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **n8n docs — Workflows, webhooks, and HTTP Request node** — Build GTM glue with webhook triggers, HTTP nodes, and a dedicated error workflow for failed runs.
- **Jen Igartua (Go Nimbly) — RevOps automation maturity** — Automate stable, well-defined processes first; automating a broken process only makes it fail faster.
- **HubSpot developer docs — API limits and webhooks** — Batch requests and back off on rate-limit responses when n8n writes to the CRM.

## Process & Threshold Guardrails

- **Phase 1: Workflow Design**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Implementation Patterns**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Common GTM Workflows**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **No error handling.** One failed API call breaks the entire pipeline.
2. **Sequential processing for large batches.** 10K records at 1 second
3. **No queue.** Processing 10K records without a pause mechanism means
4. **Credentials in workflow.** Use built-in credential store, never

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
| Deep-dive reference | `references/automation-playbook-index.md` | Domain reference material |
| Deep-dive reference | `references/gtm-automation-expert-playbook.md` | Domain reference material |
| Deep-dive reference | `references/gtm-flow-catalog.md` | Domain reference material |
