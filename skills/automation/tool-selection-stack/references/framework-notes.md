# Tool Selection Stack — Framework Notes

Operational reference for `tool-selection-stack` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Jen Igartua (Go Nimbly) — Stack layering** — Layer the stack as must-have basics, performance boosters, and delighters; don't buy boosters before basics work.
- **Jesse Ouellette — Lean stack** — Start with the fewest tools that run the process, and add a tool only when a stable process is bottlenecked.
- **Eric Nowoslawski — Agency stack** — Cold email infra at scale — 2 inboxes/domain, backup inboxes, Creative Ideas testing.
- **HubSpot Academy — CRM automation** — Lifecycle stages, object model, and workflow enrollment patterns.

## Process & Threshold Guardrails

- **Phase 1: Stage Assessment**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Stack by Stage**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Stack Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Cost Optimization**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Buying enterprise tools early** — $25K ZoomInfo at $500K ARR. Start
2. **Tool overlap** — paying for two sequencers, three enrichment tools.
3. **No verification in stack** — enrichment without verification means
4. **Tool as strategy** — tools execute strategy, not define it. Build the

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
| Deep-dive reference | `references/gtm-automation-expert-playbook.md` | Domain reference material |
