# Growth Experimentation — Framework Notes

Operational reference for `growth-experimentation` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Sean Ellis & Morgan Brown (Hacking Growth)** — coined "growth hacking."
North Star Metric. Growth experimentation loop: analyze → ideate →
prioritize → test → learn.
- **Brian Balfour (Reforge, ex-HubSpot VP Growth)** — increasing HubSpot's
experiment velocity from 5 to 20/week produced 3x growth rate improvement.
Four Fits Framework: Market-Product, Product-Channel, Channel-Model,
Model-Market.
- **Andrew Chen (a16z, ex-Uber Growth)** — The Cold Start Problem. Growth
teams at scale.
- **Fareed Mosavat (Reforge, ex-Slack Growth)** — experimentation systems.

## Process & Threshold Guardrails

- **Phase 1: Set the North Star Metric**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: ICE Scoring**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Growth Sprint Cadence**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Experiment Design**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: 4 Layers of Experiments**: Follow the phase sequence and verify inputs before advancing.
- 1. Channel/tactic assessment — test how channels impact conversions
- 2. Offer optimization — pricing, packaging, trial length
- 3. Message personalization — copy and creative by segment

## Common Pitfalls to Prevent

1. **Tests too large** — redesigning entire onboarding (4 weeks to build)
2. **No learning repository** — running 50 experiments without documenting
3. **Statistical ignorance** — calling a test at 70% confidence produces
4. **Winner's bias** — only shipping winners without understanding losers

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
