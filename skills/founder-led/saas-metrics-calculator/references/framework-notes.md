# Saas Metrics Calculator — Framework Notes

Operational reference for `saas-metrics-calculator` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **David Skok (forEntrepreneurs).** LTV:CAC, CAC payback, fully loaded S&M —
canonical formulas for diligence.
- **Jason Lemkin / David Sacks.** Burn multiple = net burn ÷ net new ARR;
primary capital-efficiency gate at Series A+. → `references/david-sacks-saas-metrics.md`
- **Bessemer Cloud Atlas.** Rule of 40, stage benchmarks, PLG essays.
→ `references/bessemer-cloud-atlas.md`
- **SaaS Capital / KeyBanc.** Stage benchmarks for private B2B SaaS.
- **Meritech Capital.** Public SaaS cohort — implied ARR, Rule of 40 composition, NRR medians. `references/meritech-saas-benchmarks.md`. Reconcile private vs public → `references/benchmark-reconciliation.md`.

## Process & Threshold Guardrails

- **Phase 1: Input Collection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Calculation**: Follow the phase sequence and verify inputs before advancing.
- 1. Revenue & Growth (MRR, ARR, ARPA, ARR/Employee)
- 2. Retention & Health (Churn, NRR, GRR, Quick Ratio)
- 3. Efficiency & Unit Economics (LTV, CAC, LTV:CAC, CAC Payback, Magic Number,
- **Phase 3: Stage-Aware Benchmarking**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Diagnosis and Recommendations**: Follow the phase sequence and verify inputs before advancing.
- 1. **If Churn > 2% monthly:** Fix retention before scaling growth. High churn

## Common Pitfalls to Prevent

1. **Raw-revenue LTV.** Using total revenue instead of contribution margin.
2. **Under-counting CAC.** "Our CAC is $200" but you only counted ad spend,
3. **Mixing time periods.** Using last month's spend but this quarter's new
4. **Company-wide averages hiding problems.** Your enterprise segment might
5. **Ignoring the Burn Multiple.** Growth at all costs is dead. A company growing
6. **Annualizing monthly churn wrong.** Monthly churn of 2% ≠ 24% annual churn.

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
| Deep-dive reference | `references/benchmark-reconciliation.md` | Domain reference material |
| Deep-dive reference | `references/bessemer-cloud-atlas.md` | Domain reference material |
| Deep-dive reference | `references/bookings-billings-revenue-matrix.md` | Domain reference material |
| Deep-dive reference | `references/david-sacks-saas-metrics.md` | Domain reference material |
| Deep-dive reference | `references/gtm-lifecycle-stages.md` | Domain reference material |
| Supporting template | `templates/mrr-bridge-template.md` | Supplemental worksheet |
