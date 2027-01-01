# Paid Advertising — Framework Notes

Operational reference for `paid-advertising` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Meta Advantage+ campaigns** — Use broad targeting with diversified creative, and feed server-side conversions so the algorithm optimizes on real outcomes.
- **Google Ads — Performance Max** — Set conversion goals and audience signals, and exclude brand terms so PMax doesn't claim demand you already own.
- **LinkedIn Campaign Manager** — Target by company, job function, and seniority; respect minimum audience sizes and use Lead Gen Forms for low-friction capture.

## Process & Threshold Guardrails

- **Phase 1: Platform Selection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: LinkedIn Ads Deep Dive**: Follow the phase sequence and verify inputs before advancing.
- 1. **Top-of-funnel:** Sponsored content promoting educational content. CTA:
- 2. **Middle-of-funnel:** Retargeting website visitors with case studies. CTA:
- 3. **Bottom-of-funnel:** Message Ads to decision-makers who engaged. CTA:
- **Phase 3: Google Ads for B2B**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Meta Ads for B2B**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Measurement**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **LinkedIn as the only platform.** LinkedIn gets you targeting but misses
2. **Not enough budget to test.** LinkedIn at $1K/mo won't produce meaningful
3. **B2C metrics for B2B.** Cost per lead is meaningless if those leads don't
4. **No retargeting.** 97% of first-time visitors don't convert. Retargeting
5. **Creative fatigue.** Same ad for 6 weeks burns out. Rotate creative every

## Artifact Quality Criteria

- [ ] Platform selection matches ICP and budget
- [ ] All four major pixels installed (LinkedIn, Google, Meta, TikTok)
- [ ] UTM parameters standardized across all campaigns
- [ ] Campaign structure has clear funnel stage per campaign
- [ ] Budget allocation per platform with rationale
- [ ] Measurement: cost per demo, pipeline, closed revenue (not just leads)

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
