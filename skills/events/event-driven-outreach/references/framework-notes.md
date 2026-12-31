# Event Driven Outreach — Framework Notes

Operational reference for `event-driven-outreach` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Josh Braun — Relevance-first outreach** — Lead with the specific event context and a low-pressure question; skip the generic 'will you be at the booth?' pitch.
- **Winning by Design — SPICED** — Discovery framework — Situation, Pain, Impact, Critical Event, Decision; use it to qualify event conversations before handoff.
- **Forrester (SiriusDecisions) — Demand Waterfall** — Tag event-sourced and event-influenced leads so follow-up conversion is measured by stage.

## Process & Threshold Guardrails

- **Phase 1: Pre-Event (2-3 weeks before)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: On-Site (During the event)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Post-Event (1-7 days after)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Non-Attendee Outreach**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: ROI Measurement**: Follow the phase sequence and verify inputs before advancing.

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
