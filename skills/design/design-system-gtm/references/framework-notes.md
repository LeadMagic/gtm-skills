# Design System Gtm — Framework Notes

Operational reference for `design-system-gtm` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Brad Frost — Atomic Design** — Build from tokens and atoms up to templates so every one-pager, deck, and email stays consistent.
- **W3C Design Tokens Community Group — Format spec** — Store color, type, and spacing as named tokens in a portable format that agents and tools can read.
- **Nathan Curtis (EightShapes) — Design system documentation** — Document each component's purpose, usage rules, and do/don't examples, not just its appearance.
- **Dan Mall — Design That Scales** — Treat the system as a product with owners, contribution rules, and a release process.

## Process & Threshold Guardrails

- **Phase 1: Visual Identity System**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Voice and Tone Guide**: Follow the phase sequence and verify inputs before advancing.
- 1. **Direct** — no hedging, no "we believe," no "it could be argued." Say the thing.
- 2. **Data-backed** — every claim has a number or source. "Most teams" → "73% of teams."
- 3. **Opinionated** — take positions. "We recommend X, not Y" not "There are several approaches."
- 4. **Concrete** — "47% reply rate" not "industry-leading engagement."
- 5. **Confident but not arrogant** — "Here's what works" not "We're revolutionizing."
- **Phase 3: Asset Templates**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Brand Guardrails**: Follow the phase sequence and verify inputs before advancing.
- **Integration with Claude Code Design**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Vague voice guidelines.** "Professional and friendly" is useless. Agents
2. **RGB without hex.** AI agents reference hex codes for HTML/CSS generation.
3. **No CSS variable output.** Agents generating HTML need copy-pasteable CSS.
4. **Ignoring dark mode.** Many agent-generated artifacts (dashboards,
5. **No guardrails.** Without explicit rules, agents will improvise — and
6. **Design system as PDF.** If your design system is a Figma file or PDF,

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
