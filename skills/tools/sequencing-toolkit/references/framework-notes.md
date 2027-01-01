# Sequencing Toolkit — Framework Notes

Operational reference for `sequencing-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Smartlead — Unlimited mailboxes, auto-rotation, AI reply categorization** — Unlimited mailboxes, master inbox, and agency-scale cold email ops.
- **Instantly — Warmup pool, campaign optimization, unified inbox** — Mailbox rotation, campaign caps, and deliverability-first sending setup.
- **Salesloft — Rhythm cadences, Conversations, multi-channel orchestration** — Cadence + coaching rhythm; rhythm-based pipeline management.
- **Outreach — Enterprise sequencing, triggers, analytics** — Sequence governance, task-based selling, and CRM-locked cadences.
- **Lemlist — Personalized images/video, multi-channel sequences** — Multichannel sequences — email, LinkedIn, calls in one enrollment.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the sequencing-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **No warmup.** New mailbox sends 50 emails/day day 1. Spam folder. Burned domain.
2. **One mailbox doing everything.** 200 emails/day from one mailbox. Instant spam.
3. **No A/B testing.** Same copy forever. Ignorance about what works. Fix: Always

## Artifact Quality Criteria

- [ ] All required sections complete
- [ ] Output matches the user's stated need
- [ ] No vague or unsupported claims
- [ ] Frameworks cited where applicable

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/platform-comparison.md` | Domain reference material |
| Supporting template | `templates/sequence-architecture.md` | Supplemental worksheet |
