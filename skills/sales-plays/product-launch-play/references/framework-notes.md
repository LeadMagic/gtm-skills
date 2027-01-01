# Product Launch Play — Framework Notes

Operational reference for `product-launch-play` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Force Management — Command of the Message** — Build differentiation around required capabilities and proof, so the response to a launch is about outcomes, not features.
- **Winning by Design — SPICED** — Discovery framework — Situation, Pain, Impact, Critical Event, Decision; the launch creates a critical event to qualify around.
- **Klue — Competitive battlecards** — Update battlecards within days of a competitor launch so reps have approved talk tracks.

## Process & Threshold Guardrails

- **Variant A: Competitor Launch Response**: Follow the phase sequence and verify inputs before advancing.
- **Variant B: Target Account Product Launch Response**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Trashing the competitor launch.** 'Their new feature is terrible' burns credibility. Fix: acknowledge the launch neutrally, then offer a nuanced perspective — 'The feature addresses [problem]. Most teams find that [nuanced take].'
2. **Waiting for the news cycle.** Sending a competitive displacement email two weeks after launch means the prospect already formed their opinion. Fix: rapid response within 48 hours.
3. **No active-deal triage.** When a competitor launches something new, your existing pipeline is at risk. Fix: immediately identify every open deal where that competitor is involved, brief your champion, and reassess MEDDICC.
4. **Target account launch = generic congratulations.** The same opener every vendor sends. Fix: connect their launch initiative to a specific operational challenge — 'When companies launch [product type], they typically need [capability]. How are you handling that?'
5. **Ignoring that launches create new buying committees.** A product launch forms a new team — new decision-makers, new budget, new tool requirements. Fix: map the new initiative's org chart, not the existing one, and reach the people who just got budget.

## Artifact Quality Criteria

- [ ] Both variants covered: Variant A (competitor launch response) and Variant B (target account product launch)
- [ ] Competitor launch: rapid response window is 24-48 hours — first outreach within that window claims the perspective
- [ ] Battlecard refresh: updated within 72 hours with what the launch means vs marketing hype, feature comparison, architectural comparison, and customer impact
- [ ] Active deal outreach: every deal where the competitor is involved gets a champion brief within 48 hours and a MEDDICC competitive position reassessment
- [ ] Target account launch: outreach connects their product initiative to a supporting capability your product provides for companies launching products
- [ ] Timing alignment: target account launch = new budget + new team + new workflows — outreach positions your product as part of the ecosystem they're building

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
