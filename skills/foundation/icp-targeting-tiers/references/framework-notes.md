# Icp Targeting Tiers — Framework Notes

Operational reference for `icp-targeting-tiers` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Jason Lemkin & Mark Roberge — From Survival to Thrival.** Moving upmarket
to enterprise is a Thrival-stage decision — only after Survival ($0–$2M) and
early Thrival ($2M+) motions are repeatable. Enterprise requires different ACV,
cycle length, stakeholders, and sales capacity. Load `abm-strategy` and
`multi-thread-orchestration` when targeting the enterprise tier.
- **OpenView (Bartlett, Poyar)** — Company size segmentation for PLG. SMB:
self-serve, product-led. Mid-market: product-led + sales assist. Enterprise:
sales-led with product support.
- **Winning by Design** — GTM motion determined by ACV, not company size.
$1K ACV = transactional. $10K ACV = consultative. $100K ACV = strategic.
- **Jason Lemkin (SaaStr)** — "You can't sell $10/month to SMBs and $100K/year
to enterprises with the same motion."

## Process & Threshold Guardrails

- **Phase 1: Tier Assignment**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Motion Assignment**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Messaging by Tier**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Sales Process by Tier**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: When Tiers Collide**: Follow the phase sequence and verify inputs before advancing.
- 1. **SMB pricing with enterprise expectations.** Enterprise buyer at SMB
- 2. **Enterprise motion for SMB deals.** 6-week sales cycle for a $2K deal.
- 3. **Mid-market stuck in between.** Not big enough for enterprise motion,

## Common Pitfalls to Prevent

1. **Segmenting by employee count only.** A 30-person cybersecurity company
2. **One motion for all tiers.** The rep who closes $100K enterprise deals
3. **Enterprise features for SMB customers.** "We have SSO and audit logs!"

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
| Deep-dive reference | `references/icp-tiering-cheatsheet.md` | Domain reference material |
