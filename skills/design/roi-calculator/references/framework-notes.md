# Roi Calculator — Framework Notes

Operational reference for `roi-calculator` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Madhavan Ramanujam** — Monetizing Innovation (WTP research)
- **ValueSelling Framework** — Value pyramid and quantified value
- **David Skok — SaaS Unit Economics** — SaaS metrics — CAC payback, LTV/CAC, unit economics by stage.
- **MEDDICC — Economic Buyer + Metrics (quantified value)** — Qualification scorecard — Metrics, Economic buyer, Decision criteria, Champion, Competition.
- **Gartner** — TCO and ROI methodology

## Process & Threshold Guardrails

- **Phase 1: Identify Value Drivers**: Follow the phase sequence and verify inputs before advancing.
- 1. What changes? (current state → future state)
- 2. How much changes? (specific number)
- 3. What's that worth? (× unit cost or value)
- 4. What's the source? (customer data, industry research, internal measurement)
- **Phase 2: Build Scenario Models**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Build the Calculator**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Assumption Documentation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: MEDDICC Integration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: Deliverables**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Aggressive as default.** Showing only the aggressive scenario trains
2. **Unrealistic assumptions.** "You'll save 40 hours/week" when your best
3. **Black-box calculator.** "Trust us, the math works" is not a business case.
4. **One-size output.** A CFO cares about 3-year NPV. A VP Sales cares about
5. **No source on assumptions.** "Industry average" without naming the source
6. **Ignoring implementation cost.** "The software is $50K/year, therefore ROI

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
