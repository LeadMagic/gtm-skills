# Attribution — Framework Notes

Operational reference for `attribution` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Bizible (Marketo/Marketo Measure) — Multi-Touch Attribution** — The most widely deployed B2B multi-touch attribution system. Bizible's model maps every marketing and sales touch across the customer journey, weighting touches based on position (FT, LC, even, U-shaped, W-shaped, custom). Acquired by Adobe/Marketo, it's the enterprise standard.
- **Full Circle Insights (Salesforce-native)** — Attribution built inside the CRM rather than appended to it. The implicit criticism of marketing-platform-first attribution is that it misses sales touches. Full Circle captures both marketing and sales activity within the CRM.
- **Google Analytics — Attribution Models** — The most accessible attribution implementation, now with algorithmic attribution as the default in GA4. Google's shift from rules-based to machine-learning-based attribution reflects the industry trend toward algorithmic models.
- **DreamData — B2B Attribution** — Account-based attribution for companies where multiple stakeholders influence a deal. Critical distinction: person-level attribution credits the individual who converted; account-level attribution distributes credit across the buying group.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **GTM motion**: What is your primary GTM motion? (Product-led growth, sales-led, channel/partner-led, marketing-led, hybrid?)
- 2. **Average sales cycle**: How long from first touch to closed-won? (30 days, 90 days, 180 days, 12+ months?) This determines the lookback window.
- 3. **Buying group size**: How many people typically influence a purchase? (Single decision-maker, 3-5 person committee, 6+ enterprise buying group?) Determines person-level vs account-level attribution.
- 4. **Channel mix**: What channels are active? (Outbound email, inbound/content, paid ads, events, partners, referrals, social, direct, product-led?)
- 5. **Data sources**: Where are touchpoints tracked? (CRM, marketing automation, product analytics, ad platforms, webinar platform?)
- 6. **Current attribution**: What attribution model, if any, is currently in use? What metrics does marketing currently report? What does sales report?
- 7. **UTM status**: Are UTMs consistently applied? Is there a UTM taxonomy documented? Who enforces it?
- **Phase 2: UTM Governance and Hygiene Audit**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Touchpoint Data Assembly**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Using last-touch attribution for everything.** Last-touch gives 100% credit to the final touch. For B2B with 6-month sales cycles and 10+ touches, this systematically credits your CRM/branded-search/outbound and zeroes out your content, events, and awareness channels. You then "optimize" by cutting the channels that created the conditions for conversion. This is the single most expensive attribution error.
2. **Building attribution without UTM governance.** If your UTM data is inconsistent, missing, or duplicated, no attribution model can produce reliable results. Attribution quality is bounded by UTM quality. Fix UTM hygiene first, then model.
3. **Selecting an attribution model without stakeholder buy-in.** The "correct" attribution model that marketing uses but sales ignores creates organizational dysfunction. Better to use a slightly suboptimal model that both teams trust than an optimal model that one team dismisses. Involve sales leadership in model selection.
4. **Ignoring offline touches.** Events, phone calls, in-person meetings, and direct mail often don't have digital tracking. If these are significant in your GTM motion, your attribution data is incomplete. Add manual touch logging or proxy metrics (e.g., "event attendee → opportunity created within 30 days" as a rule-based attribution).
5. **Not handling multi-person buying groups.** Person-level attribution credits the individual who converted, but in enterprise B2B, 5-10 people influence the decision. If you only attribute to the contact who became the opportunity, you miss the influence of the champion, the economic buyer, and the technical evaluator. Use account-level attribution for enterprise.
6. **Attribution windows too short or too long.** Too short: you miss early-stage touches that educated the buyer (especially for long sales cycles). Too long: you credit touches from 18 months ago that are no longer relevant. Set the window based on your actual sales cycle data (90th percentile time from first touch to close for won deals).
7. **Treating attribution as a one-time setup.** Attribution models should be reviewed quarterly. Channel mix changes, buyer behavior evolves, campaign types shift. A model built on 2023 data may be wrong for 2024. Schedule quarterly model reviews.

## Artifact Quality Criteria

- [ ] Has UTM hygiene been audited and scored before attribution modeling?
- [ ] Are at least 4 attribution models compared, not just one "preferred" model?
- [ ] Does the model selection align with the company's GTM motion and sales cycle?
- [ ] Are channel costs fully loaded (people + media + tools + content)?
- [ ] Is the assist ratio reported to show channels undervalued by the primary model?
- [ ] Is there a clear source-of-truth designation and data governance plan?
- [ ] Are attribution model limitations acknowledged (cookie gaps, offline touches, time windows)?
- [ ] Would both marketing and sales leadership trust these numbers?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
