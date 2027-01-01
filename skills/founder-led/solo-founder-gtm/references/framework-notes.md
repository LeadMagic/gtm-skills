# Solo Founder Gtm — Framework Notes

Operational reference for `solo-founder-gtm` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Winning by Design GTM Index** — Self-assess your GTM maturity 1-10 across
6 models: Revenue, Data, Math, Operating, Growth, GTM. Score below 6: fix
fundamentals before scaling the team.
- **SaaStr (Jason Lemkin)** — ACV thresholds. Founder must personally close
10-20 deals before hiring. VP Sales before $2M ARR: 70% failure rate.
- **David Skok** — Unit economics. CAC payback, LTV:CAC ratios by stage.
Bootstrapped SaaS often hits 5-10x LTV:CAC organically.
- **Sean Ellis** — PMF survey: ≥40% "very disappointed" among active users signals
must-have product. Run before scaling spend or hires (`pmf-testing-playbook.md`).
- **Rob Walling (TinySeed/MicroConf).** Bootstrap path: profitable growth,
acquisition optionality without default VC. See `saas-outcomes/references/bootstrap-vs-vc-paths.md`
and `saas-outcomes/references/bootstrap-founder-playbook.md`.
- **Tyler Tringas (Calm Company Fund).** Bootstrapper-friendly capital; profitability
before blitz — pairs with `saas-outcomes/templates/bootstrap-capital-plan.md`.

## Process & Threshold Guardrails

- **Phase 1: Stage Assessment**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Tool Stack by Stage**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: AI Agents as Org**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Comp Budget Before First Hire**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Hiring Triggers**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: WbD GTM Index Self-Assessment**: Follow the phase sequence and verify inputs before advancing.
- 1. **Revenue Model:** Is your pricing clear? Do you know your ACV, churn, LTV?
- 2. **Data Model:** Can you answer "how many qualified leads this month?"

## Common Pitfalls to Prevent

1. **Hiring before the motion works.** If the founder can't close 10-20 deals
2. **Enterprise tools at startup stage.** $25K ZoomInfo at $500K ARR is capital
3. **SDR as first hire.** A full-stack AE who can prospect AND close is the
4. **No AI leverage.** One founder + AI tools outperforms 3 junior hires at
5. **Skipping self-assessment.** The GTM Index surfaces what's broken before

## Artifact Quality Criteria

- [ ] Revenue stage correctly identified
- [ ] Tool stack appropriate for stage (not over-buying)
- [ ] Hiring triggers clear with ARR thresholds
- [ ] AI agents configured before any hire
- [ ] GTM Index self-assessment completed
- [ ] Unit economics calculated (CAC, LTV, payback)

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/activation-playbook.md` | Domain reference material |
| Deep-dive reference | `references/gtm-lifecycle-stages.md` | Domain reference material |
| Deep-dive reference | `references/lifecycle-metrics-by-stage.md` | Domain reference material |
| Deep-dive reference | `references/pmf-signal-checklist.md` | Domain reference material |
| Deep-dive reference | `references/pmf-testing-playbook.md` | Domain reference material |
