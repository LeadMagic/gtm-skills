# Abm 1 To 1 — Framework Notes

Operational reference for `abm-1-to-1` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **ITSMA Strategic ABM** — Tier-based ABM (1:1 / 1:few / 1:many); measure pipeline from target accounts, not lead volume.
- **Force Management Command of the Message** — Command of the Message — persona-specific value narrative and differentiation per stakeholder.
- **John Ruhlin Giftology** — Go-deep-not-wide relationship gifting; remarkable personalization beats logo swag.
- **Sendoso Sending Platform** — Sending platform for physical touchpoints — address verify, warehouse, CRM triggers.

## Process & Threshold Guardrails

- **Phase 1: Account Deep Dive (2-4 hours per account)**: Follow the phase sequence and verify inputs before advancing.
- 1. **Financial:** Revenue, growth rate, profitability, recent funding/earnings
- 2. **Strategic:** 10-K/earnings call priorities, analyst reports, CEO interviews
- 3. **Org chart:** Economic buyer, champion, influencers, blockers, exec sponsor
- 4. **Tech stack:** BuiltWith/Wappalyzer teardown, gaps your product fills
- 5. **Initiatives:** Hiring patterns, new offices, product launches, reorgs
- 6. **Competitors:** Who they use now, contract renewal timing, dissatisfaction signals
- 7. **Content:** What they read, who they follow, conference talks they give
- **Phase 2: Account Plan**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Executive Engagement**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Treating ABM as a marketing-only initiative.** ABM requires tight sales alignment. Without BDRs assigned to specific accounts and shared account briefs, marketing produces content nobody uses. Fix: weekly ABM standups with marketing + BDRs + AEs.
2. **One-size-fits-all tiering.** Applying the same playbook to Tier 1 and Tier 3 accounts. Fix: Tier 1 gets custom content and executive engagement; Tier 3 gets automated personalization.
3. **Measuring ABM on MQLs.** ABM success is pipeline from target accounts, not lead volume. Fix: track coverage %, engagement depth, pipeline created, and win rate by tier.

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
