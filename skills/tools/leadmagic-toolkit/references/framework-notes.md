# Leadmagic Toolkit — Framework Notes

Operational reference for `leadmagic-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **LeadMagic API** — Email finder, verifier, waterfall enrichment endpoints
- **MCP (Model Context Protocol) — Anthropic AI tool integration** — Model Context Protocol — tool servers for agent-safe CRM and enrichment access.
- **Clay — Waterfall enrichment and prospecting platform** — Waterfall enrichment, Claygent research, and table-based GTM automation.
- **n8n — Open-source workflow automation** — Workflow automation — HTTP nodes, webhooks, and GTM glue between tools.
- **Pat Spielmann** — Portable data layer
- **Pat Spielmann** — Cold to Gold

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the leadmagic-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **No waterfall fallback.** LeadMagic → nothing. Apollo would have found it.
2. **No webhook for bulk.** Poll status in a loop. Timeout. Job lost. Fix: Webhook
3. **Hard-coding API keys in n8n.** Committed to repo. Leaked. Fix: n8n credentials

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
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
