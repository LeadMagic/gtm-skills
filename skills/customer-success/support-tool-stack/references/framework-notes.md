# Support Tool Stack — Framework Notes

Operational reference for `support-tool-stack` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Intercom** — Conversational Support Framework
- **Plain — API-first headless support and BYOAI via MCP** — Model Context Protocol — tool servers for agent-safe CRM and enrichment access.
- **Zendesk** — Omnichannel CX Maturity Model
- **Help Scout** — Support-Driven Growth (Bezos: customer obsession)
- **Klaus/Maestro QA** — Support Quality Framework

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the support-tool-stack deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Overbuying for stage.** Zendesk Enterprise at $115/seat for a 2-person CS
2. **No macros at launch.** CS team retyping the same 10 responses 50x/day is
3. **Chat widget on every page.** Messenger/Beacon on every page = noise. Fix:
4. **AI agent without training data.** Launching Fin or Answer Bot with 3 help
5. **No CSAT follow-up.** Collecting "1/5" ratings without human follow-up
6. **Ignoring the knowledge base.** Most support volume comes from the same 20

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
| Deep-dive reference | `references/byoai-headless-stack.md` | Domain reference material |
