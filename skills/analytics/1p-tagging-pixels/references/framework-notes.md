# 1P Tagging Pixels — Framework Notes

Operational reference for `1p-tagging-pixels` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Google Tag Manager — Server-side tagging** — Route tags through a first-party server container so conversion data survives browser restrictions and you control exactly what leaves your domain.
- **Meta Conversions API** — Send server events alongside the pixel with a shared event_id so Meta deduplicates them and recovers conversions lost to browser blocking.
- **Google Ads — Enhanced conversions** — Hash first-party customer data (SHA-256) at conversion time to raise match rates without third-party cookies.
- **Google Consent Mode v2** — Gate tag behavior on the visitor's consent state; required for EEA traffic to keep measurement and remarketing eligible.

## Process & Threshold Guardrails

- **Phase 1: Pixel Inventory**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: UTM Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Server-Side Tagging**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Consent Management**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Identity Resolution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Client-side only.** 30-40% of browser events are lost to ad blockers.
2. **No UTM standardization.** "linkedin", "LinkedIn", "li", "lnkd" are
3. **Tracking without consent.** GDPR fines up to 4% of global revenue.
4. **Pixel duplication.** Same pixel fired twice = double-counted conversions.
5. **3P dependency without 1P transition.** 3P data is dying. 1P data is the

## Artifact Quality Criteria

- [ ] All four major pixels installed (LinkedIn, Meta, Google, TikTok)
- [ ] GA4 configured with conversion events
- [ ] UTM taxonomy documented and enforced
- [ ] Server-side tagging implemented (or roadmap with timeline)
- [ ] Consent management active for EU traffic
- [ ] Identity resolution configured for ABM accounts
- [ ] Conversion event map: every meaningful action tracked

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
