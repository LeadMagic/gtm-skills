# Fundraising Strategy — Framework Notes

Operational reference for `fundraising-strategy` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Jason Lemkin (SaaStr).** 3x YoY at seed; burn multiple gates at A/B;
VP Sales hiring ~$2M ARR.
- **Christoph Janz (Point Nine).** ARR napkin — stage-appropriate growth expectations.
- **David Skok.** Unit economics before scale — LTV:CAC, payback.
- **Rob Walling (TinySeed).** Bootstrap-first path; raise from strength at $1–2M ARR.
- **Brad Feld — Venture Deals.** Term sheet mechanics (not valuation advice).
Load `references/vc-milestone-gates.md` for round-by-round metric gates.
**Investor diligence:** Present **committed ARR bridge** (not bookings TCV) aligned with
`references/saas-mrr-accounting-nuances.md`. Clean books handoff → `references/saas-tax-founder-awareness.md`.
Annual budget scenario → `references/gtm-budget-playbook.md` + `financial-modeling`.

## Process & Threshold Guardrails

- **Phase 1: Preparation (4-6 weeks before first meeting)**: Follow the phase sequence and verify inputs before advancing.
- 1. **Pitch deck** (12-15 slides, see pitch-deck-builder skill for structure)
- 2. **Financial model** (3-year projections, unit economics, hiring plan)
- 3. **Data room** (incorporation docs, cap table, customer contracts, financials, team bios, product roadmap)
- 4. **Target investor list** (20-50 funds, researched for fit)
- 5. **Warm introductions** (no cold emailing VCs — find mutual connections)
- **Phase 2: Pipeline Building (Weeks 1-2 of active raise)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: The First Meeting (30 min)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: The Process (Weeks 3-8)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Term Sheet Evaluation**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Fundraising before you're ready.** If growth is under 10% MoM and retention
2. **Taking the first term sheet.** Unless it's from your dream investor with
3. **Over-raising on SAFEs.** Multiple SAFE rounds with escalating caps create a
4. **Neglecting the partner meeting.** First meeting is screening. Partner meeting
5. **Announcing before money hits the bank.** Term sheets fall through. Wires can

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
| Deep-dive reference | `references/benchmark-reconciliation.md` | Domain reference material |
| Deep-dive reference | `references/gtm-budget-playbook.md` | Domain reference material |
| Deep-dive reference | `references/saas-mrr-accounting-nuances.md` | Domain reference material |
| Deep-dive reference | `references/saas-tax-founder-awareness.md` | Domain reference material |
| Deep-dive reference | `references/vc-milestone-gates.md` | Domain reference material |
