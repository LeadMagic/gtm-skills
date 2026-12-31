# Plg Strategy — Framework Notes

Operational reference for `plg-strategy` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **OpenView (Blake Bartlett, Kyle Poyar, Mackey Craven)** — coined PLG. 3
pillars: design for end user, deliver value before capturing value, invest
in product with GTM intent. PLG companies 2x more likely to grow 100% YoY.
- **Wes Bush (ProductLed)** — 5 levels of PLG maturity. 434+ companies, $1B+
self-serve revenue. Freemium conversion: 5%. Free trial conversion: 17%.
- **Kyle Poyar (Growth Unhinged)** — PLG benchmarks, pricing, product-led
marketing. Activation rate benchmarks: 20-40% normal.
→ `references/kyle-poyar-growth-unhinged.md`
- **Elena Verna (Reforge / Amplitude advisor)** — Growth **loops** over funnels;
PQL routing; product-led + sales-assist hybrid. Pair Wes Bush onboarding
with Verna loop design. → `references/elena-verna-plg-growth.md`
- **Guillermo Rauch (Vercel)** — when the buyer is a developer, PLG runs through
developer experience: open-source/framework flywheel, ungated docs, and
self-serve that pulls enterprise sales. For the developer-specific motion, use
`developer-gtm`.

## Process & Threshold Guardrails

- **Phase 1: Model Selection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: PQL Scoring**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Activation Optimization**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: PLG Metrics**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **PLG without product readiness** — 97% want to try before buying, but
2. **Freemium without conversion path** — a free tier without a clear
3. **Blended metrics** — PLG and sales-led metrics don't mix. Track separately.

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
| Deep-dive reference | `references/elena-verna-plg-growth.md` | Domain reference material |
| Deep-dive reference | `references/kyle-poyar-growth-unhinged.md` | Domain reference material |
