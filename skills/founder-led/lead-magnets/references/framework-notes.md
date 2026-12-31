# Lead Magnets — Framework Notes

Operational reference for `lead-magnets` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Brian Balfour — Growth Loops** — Growth loops — acquisition/retention loops, not funnel-only thinking.
- **Dan Martell** — SaaS Lead Magnets
- **SparkToro** — Audience Research

## Process & Threshold Guardrails

- **Phase 1: Magnet Ideation**: Follow the phase sequence and verify inputs before advancing.
- 1. Does this solve a problem my ICP loses sleep over?
- 2. Would they pay money for this if I charged? (If no → not valuable enough)
- 3. Can they consume/use it in under 10 minutes? (If no → too much friction)
- 4. Is this something they'd forward to a colleague? (If no → not remarkable)
- 5. Does this naturally lead to our product? (If no → bad lead source)
- **Phase 2: Build vs Buy**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Landing Page Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Distribution Strategy**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Post-Capture Nurture**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Gating something nobody wants.** "Download our company overview PDF" is not
2. **Too many form fields.** Name + Email + Phone + Company + Role + "How did
3. **Delayed delivery.** "Thanks! We'll email you the magnet within 24 hours."
4. **No nurture sequence.** Capturing an email and doing nothing with it is
5. **Magnet disconnected from product.** A lead magnet about "10 best coffee
6. **Building instead of testing.** Spending $15K and 6 weeks on a calculator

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
