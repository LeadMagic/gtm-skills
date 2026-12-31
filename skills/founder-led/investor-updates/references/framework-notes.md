# Investor Updates — Framework Notes

Operational reference for `investor-updates` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **YC Investor Update Template** — Consistent monthly structure
- **Jason Lemkin (SaaStr)** — Board metrics: growth, burn multiple, NRR
- **David Skok** — VC dashboard metrics (LTV:CAC, payback)

## Process & Threshold Guardrails

- **Phase 1: Monthly Update Structure**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Writing Principles**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Board Deck (quarterly)**: Follow the phase sequence and verify inputs before advancing.
- 1. Strategy review (are we on track?)
- 2. Financial performance (vs plan, vs prior quarter)
- 3. Product roadmap (what shipped, what's next)
- 4. GTM review (pipeline, conversion, CAC, payback)
- 5. Team update (org chart, gaps, hiring plan)
- **Phase 4: Crisis & Incident Investor Comms**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Fundraising Narrative**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Hiding problems.** Investors find out anyway. Problems you communicate
2. **No asks.** Investors want to feel useful. If you never ask for anything,
3. **Sending only when things are good.** The months you don't want to send
4. **Dense walls of text.** Nobody reads 5-page updates. One page. Metrics
5. **Inconsistent format.** Different structure every month means investors

## Artifact Quality Criteria

- [ ] Headline communicates the most important thing this month
- [ ] All key metrics present (MRR, churn, customers, cash, runway)
- [ ] Wins are specific and quantified
- [ ] Challenges are honest (not sugar-coated)
- [ ] Asks are specific and actionable
- [ ] Update fits on one page (or one screen)
- [ ] Sent on time (first week of the month)

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/crisis-management-playbook.md` | Domain reference material |
| Deep-dive reference | `references/saas-pr-crisis-experts.md` | Domain reference material |
