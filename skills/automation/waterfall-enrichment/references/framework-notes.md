# Waterfall Enrichment — Framework Notes

Operational reference for `waterfall-enrichment` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **DAMA-DMBOK — Data quality dimensions** — Score each provider on accuracy, completeness, validity, and timeliness, not coverage alone.
- **Clay — Waterfall enrichment** — Query providers in sequence and stop at the first validated result to control cost.
- **Google and Yahoo — Bulk sender requirements (2024)** — Validate every email the waterfall returns; bounces and complaints from bad data damage sender reputation.

## Process & Threshold Guardrails

- **Phase 1: Three Separate Waterfalls**: Follow the phase sequence and verify inputs before advancing.
- 1. Clay native / Clearbit (cheap, broad)
- 2. Apollo Company (mid-cost, good SMB coverage)
- 3. ZoomInfo (expensive, enterprise depth)
- 4. Claygent AI research (unstructured, last resort)
- 1. LeadMagic Email Finder (verified results, pay-per-result)
- 2. Apollo (270M+ contacts, subscription)
- 3. Hunter.io (domain-pattern matching)
- **Phase 2: Provider Ordering**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Conditional Fallback Logic**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **One giant waterfall for everything.** Different data types need
2. **Wrong provider order.** Sort by cost-per-hit, not coverage percentage.
3. **Skipping verification.** Every waterfall returns 5-15% stale emails.
4. **No credit caps.** Without caps, a single stubborn row can consume 15+
5. **Not re-testing provider order.** Provider performance changes quarterly.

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
