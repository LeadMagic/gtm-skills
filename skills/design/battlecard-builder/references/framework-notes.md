# Battlecard Builder — Framework Notes

Operational reference for `battlecard-builder` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Klue FIA Framework** — Fact → Impact → Act. The industry standard for
battlecard structure. Fact: the competitive insight. Impact: why it matters.
Act: what the rep says or does.
- **Klue COMP-ACT Framework** — extended framework for deeper competitive intel.
- **Force Management Command of the Message** — Defensible Differentiators.
Battlecards should map to the VMF's differentiator framework.

## Process & Threshold Guardrails

- **Phase 1: Card Type Selection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: FIA Structure**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Per-Competitor Package**: Follow the phase sequence and verify inputs before advancing.
- 1. **Why We Win** (3-5 cards) — your strongest advantages
- 2. **Why We Lose** (2-3 cards) — honest about where they win, with counters
- 3. **Objection Handling** (5-10 objections) — FIA structure per objection
- 4. **Pricing Card** — transparent comparison
- 5. **Quick Dismiss** — one-page summary for fast reference
- **Phase 4: Talk Track Principles**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Feature comparison instead of talk tracks.** A table of features is a
2. **No proof points.** "We're better at X" without evidence loses to
3. **Trashing the competitor.** "They're terrible" makes you look defensive.
4. **Stale pricing.** A battlecard with 6-month-old pricing is worse than
5. **Too long.** Reps cannot read a 3-page document during a call. One card
6. **One card for all competitors.** Different competitors attack from different

## Artifact Quality Criteria

- [ ] Complete set per competitor (Why We Win, Why We Lose, Objections, Pricing, Quick Dismiss)
- [ ] Every card has FIA structure
- [ ] Talk tracks are conversation-ready, not feature comparison tables
- [ ] Proof points are specific and verifiable
- [ ] Acknowledges competitor strengths honestly
- [ ] Pricing comparison is accurate and current
- [ ] Rep can use any card within 10 seconds of glancing at it
- [ ] Updated within last 90 days

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
