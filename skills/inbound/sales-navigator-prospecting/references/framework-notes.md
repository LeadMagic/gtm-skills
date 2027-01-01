# Sales Navigator Prospecting — Framework Notes

Operational reference for `sales-navigator-prospecting` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

**Morgan J. Ingram (AMP Social) — filter-specific prospecting.** Public thesis:
each Sales Navigator filter is a **signal** that deserves its own message —
not one recycled script. Core motions: high-intent filter stacks, **insight +
question** comments on recent posts, 24–48 hour wait before connect, saved-search
weekly alerts, and multi-thread plays per account. Trained teams at Zoom, HubSpot,
Snowflake (public positioning). Full filter tables, message library, and weekly
workflow → `references/morgan-ingram-sales-navigator.md`.
**LinkedIn SSI Methodology** — professional brand, finding people, engaging with
insights, building relationships. Use SSI as a diagnostic; Ingram's motion is the
operational layer on top.
**Richard van der Blom (Just Connecting)** — when reps also post content, apply
feed mechanics (dwell time, golden hour, no external links in posts) so profile
traffic from Sales Nav outreach converts. → `linkedin-algorithm`.

## Process & Threshold Guardrails

- **Phase 1: Audit the Current Motion**: Follow the phase sequence and verify inputs before advancing.
- 1. Export last 30 days of LinkedIn outreach: message text, filter used (if any),
- 2. Flag **one-template abuse** — same body copy across unlike filters.
- 3. Baseline response rate by message variant; set improvement target per filter.
- **Phase 2: Build High-Intent Saved Searches**: Follow the phase sequence and verify inputs before advancing.
- 1. **Active executives** — Posted last 30 days + VP/C-suite + ICP geo/industry.
- 2. **Warm to brand** — Following your company + target titles.
- 3. **Profile viewers** — Viewed your profile in last 90 days.
- **Phase 3: Write Filter-Specific Messages**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Executive Engagement (Posted-in-30-Days)**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **One script for every filter.** Wastes the strongest Sales Nav signals;
2. **Instant connect after comment.** Reads as automation; breaks trust.
3. **Skipping "viewed your profile" and "following company."** Highest-intent
4. **No tenure-based plays.** New leaders (< 1 year) and month-6–12 operators
5. **Sales Nav without profile investment.** Prospects check your profile; empty
6. **Attribution only in last-touch CRM.** LinkedIn pipeline is often dark

## Artifact Quality Criteria

- [ ] Every saved search has a unique message variant (no generic blast)
- [ ] Executive motion uses insight+question, not "great post"
- [ ] 24–48 hour wait between comment and connection request documented
- [ ] Weekly alert enabled on each saved search
- [ ] Profile optimized before outreach scales (`social-selling`)
- [ ] CRM logs filter type for reply-rate analysis
- [ ] Multi-thread plan exists for tier-1 accounts

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/morgan-ingram-sales-navigator.md` | Domain reference material |
