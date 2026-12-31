# Pitch Deck Builder — Framework Notes

Operational reference for `pitch-deck-builder` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Force Management Command of the Message** — Value Messaging Framework.
Every slide should connect to a Required Capability the buyer has articulated.
Before Scenario → PBOs → Required Capabilities → Defensible Differentiators.
- **Andy Raskin** — Strategic narrative arc: name the enemy, show the promised
land, explain why now, tease the secret sauce.
- **Corporate Visions** — message architecture. "Why change → Why you → Why now"
progression beats feature-forward presentations.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. Who is the audience? (prospect, investor, board, conference)
- 2. What persona(s)? (CTO, VP Sales, CEO, Champion, mixed)
- 3. What's the desired outcome? (meeting, investment, approval, purchase)
- 4. What are the top 3 things you want them to remember?
- 5. What proof points do you have? (metrics, logos, case studies, testimonials)
- **Phase 2: Deck Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Persona Customization**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Speaker Notes**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Feature dump.** Slides listing features without connecting to outcomes.
2. **One deck for everyone.** CTO and VP Sales care about different things.
3. **No speaker notes.** Slides without delivery guidance produce inconsistent
4. **Too many slides.** 10-11 is the sweet spot. 25 slides = nobody remembers
5. **Reading slides aloud.** The audience can read. The speaker adds context,
6. **No clear CTA.** "Let us know if you're interested" is not a next step.

## Artifact Quality Criteria

- [ ] Deck tells ONE story, not ten
- [ ] Every slide answers "so what?" for the specific audience
- [ ] Proof points are specific and verifiable
- [ ] CTA is singular and clear — one next step
- [ ] Speaker notes exist for every slide
- [ ] Persona customization applied (not one-size-fits-all)
- [ ] Deck can be presented in 20 minutes with 10 minutes for discussion

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
