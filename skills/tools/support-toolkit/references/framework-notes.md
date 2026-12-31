# Support Toolkit — Framework Notes

Operational reference for `support-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Intercom** — Conversational support, Fin AI, Product Tours
- **Zendesk** — Omnichannel CX, AI Agents, Explore analytics
- **Front** — Collaborative inbox, rule-based routing
- **Help Scout** — Docs-first support, Beacon widget

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the support-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **AI agent launched without training data.** 5 help articles → 70% wrong
2. **Chat widget on every page.** Noise. Distraction. Fix: Pricing, help center,
3. **No SLAs.** "We respond quickly" = no commitment. Fix: Specific FRT targets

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
| Deep-dive reference | `references/byoai-headless-stack.md` | Domain reference material |
| Deep-dive reference | `references/platform-comparison.md` | Domain reference material |
| Supporting template | `templates/sla-matrix.md` | Supplemental worksheet |
