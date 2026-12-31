# Board Meeting Prep — Framework Notes

Operational reference for `board-meeting-prep` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Brad Feld — Startup Boards** — Board mechanics and dynamics
- **Jason Lemkin (SaaStr)** — Metrics VCs want: NRR, burn multiple, Rule of 40
- **David Skok / Ben Murray** — Financial and unit-economics dashboard
For valuation or exit discussions, load `saas-outcomes/references/exit-metrics-matrix.md`
and `financial-modeling/references/unit-economics-exit-bridge.md`.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the board-meeting-prep deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **The 80-slide deck.** You'll present maybe 10 slides. The rest are appendix.
2. **Metrics without narrative.** "Churn is 2.8%" means nothing without "this is
3. **No decision asks.** "We'd love your thoughts on..." is a waste of board
4. **Surprising board members in the meeting.** If you're proposing a major
5. **No executive session.** This is standard governance — the board meets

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
