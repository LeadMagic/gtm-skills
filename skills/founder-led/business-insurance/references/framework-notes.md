# Business Insurance — Framework Notes

Operational reference for `business-insurance` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Vouch** — Startup insurance specialists
- **Embroker** — Tech/SaaS insurance
- **Coalition** — Cyber insurance
- **Founders Shield** — Startup risk management
- **At-Bay** — Cyber and E&O insurance

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the business-insurance deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **No E&O before enterprise deal.** Enterprise procurement asks for COI.
2. **Thinking "we're too small to get sued."** You're not. A $100K ARR startup
3. **Buying the cheapest policy.** Lowest premium = most exclusions = claims
4. **Not naming enterprise customers as additional insured.** Enterprise
5. **Lying on the application.** "We've never had a security incident." But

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
