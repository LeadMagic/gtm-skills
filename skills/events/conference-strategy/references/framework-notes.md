# Conference Strategy — Framework Notes

Operational reference for `conference-strategy` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Forrester (SiriusDecisions) — Demand Waterfall** — Measure events by the pipeline stages they create and accelerate, not by badge scans.
- **ITSMA — Account-Based Marketing** — Choose and staff events by target-account attendance, and pre-book meetings with named accounts.
- **Chris Walker — Self-reported attribution** — Add a 'How did you hear about us?' field so event influence that never appears in last-touch reporting is still captured.

## Process & Threshold Guardrails

- **Phase 1: Event Selection Matrix**: Follow the phase sequence and verify inputs before advancing.
- 1. **ICP concentration (×2):** % of attendees matching your ICP.
- 2. **Decision-maker presence (×1.5):** Are buyers there or just practitioners?
- 3. **Competitor presence:** If 3+ competitors sponsor/speak, you should too.
- 4. **Cost per qualified conversation:** Total cost / expected qualified meetings.
- 5. **Content/PR value:** Speaking slot? Press coverage? Industry credibility?
- **Phase 2: Sponsorship Evaluation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Speaking Submissions (CFP)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Booth Strategy**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Post-Event Debrief**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **No pre-event outreach.** Showing up to a conference without booked meetings wastes the investment. Fix: scrape attendee lists, research targets, and book meetings 2-3 weeks before.
2. **Booth staff without training.** Untrained staff give generic demos and fail to qualify. Fix: train on qualification questions, demo flow, and data entry before the event.
3. **No post-event follow-up system.** Leads go cold within 48 hours. Fix: Day 1 personalized follow-up, Day 3 value-add, Day 7 soft CTA.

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
