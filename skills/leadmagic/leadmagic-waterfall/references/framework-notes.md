# Leadmagic Waterfall — Framework Notes

Operational reference for `leadmagic-waterfall` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **LeadMagic docs — Email finder and validation** — Run find and validate as separate steps; only valid results should reach a sending tool.
- **DAMA-DMBOK — Data quality dimensions** — Score each waterfall step on accuracy, completeness, validity, and timeliness, not coverage alone.
- **Clay — Waterfall enrichment** — Query providers in sequence and stop at the first validated result to control cost.

## Process & Threshold Guardrails

- **Phase 1: Provider Waterfall Configuration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Clay Configuration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Credit Optimization**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Verification and Send**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Skipping verification.** Even verified-at-lookup emails can go stale.
2. **Wrong provider order.** LeadMagic first (verified results), then fallbacks.
3. **No catch-all handling.** Enterprise accounts often use catch-all domains.
4. **Claygent without "do not guess" instructions.** Without explicit
5. **Enriching before filtering.** Running email enrichment on non-ICP companies

## Artifact Quality Criteria

- [ ] LeadMagic Email Finder configured as primary provider
- [ ] Fallbacks configured with conditional logic
- [ ] COALESCE formula consolidates results correctly
- [ ] LeadMagic Email Validation runs on every found email
- [ ] Valid-only filter applied before sequencer push
- [ ] Catch-all domains routed separately
- [ ] Credit caps set per row (max 5-6)
- [ ] Test batch (50 rows) validated before scaling

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/gtm-experts-outbound-index.md` | Domain reference material |
| Deep-dive reference | `references/leadmagic-waterfall.md` | Domain reference material |
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
| Deep-dive reference | `references/waterfall-column-spec.md` | Domain reference material |
