# Brand Kit — Framework Notes

Operational reference for `brand-kit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Marty Neumeier — The Brand Gap** — A brand is the customer's gut feeling; the kit must bridge strategy and execution so every asset produces the same feeling.
- **David Aaker — Brand identity model** — Define core and extended brand identity before choosing visuals so design decisions trace back to positioning.
- **April Dunford — Obviously Awesome** — Positioning — competitive alternatives, differentiated value, target segment.

## Process & Threshold Guardrails

- **Phase 1: Logo Design**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Color Palette**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Typography**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Voice and Tone**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Asset Templates**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Logo without an icon variant.** You need a square icon for favicons,
2. **Too many colors.** More than 5 colors dilutes brand recognition. Primary
3. **Voice as "professional."** Every company claims to be professional. Be
4. **No banned words list.** Without explicit prohibitions, "leverage" and
5. **Templates that nobody uses.** If templates require a designer to operate,

## Artifact Quality Criteria

- [ ] Logo in all variants (primary, icon, wordmark, color variants)
- [ ] Color palette documented with hex codes
- [ ] Typography defined with fonts and type scale
- [ ] Voice guidelines with do's, don'ts, and banned words
- [ ] Asset templates created
- [ ] All brand elements work on light AND dark backgrounds

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
