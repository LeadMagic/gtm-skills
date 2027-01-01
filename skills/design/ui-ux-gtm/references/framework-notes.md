# Ui Ux Gtm — Framework Notes

Operational reference for `ui-ux-gtm` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### Nielsen Norman Group — 10 Usability Heuristics
1. Visibility of system status
2. Match between system and real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose, and recover from errors
10. Help and documentation
### Baymard Institute — Form UX Research
- Average form abandonment rate: 68%
- Every field removed increases conversion by 5-10%
- Inline validation reduces errors by 22%
- Single-column forms outperform multi-column by 15%
### Steve Krug — Don't Make Me Think
"Don't make me think" is the first law of usability. If a user pauses to
figure out what to do next, the design has failed.

## Process & Threshold Guardrails

- **Phase 1: Landing Page Architecture**: Follow the phase sequence and verify inputs before advancing.
- 1. **Hero (above fold — 3 seconds to communicate value):**
- 2. **Social proof (immediately after hero):**
- 3. **Value props (3-5, each with visual):**
- 4. **How it works (3 steps):**
- 5. **Detailed features (for comparison shoppers):**
- 6. **Pricing (if self-serve):**
- 7. **FAQ (address top 5 objections):**
- **Phase 2: Form Design**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Signup and Onboarding Flow**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Design over conversion.** A beautiful page with 1% conversion is worse
2. **Too many fields.** "Name + Email + Phone + Company + Role + Team Size +
3. **Inaccessible color choices.** Thin gray text on white background.
4. **No mobile testing.** "Our B2B buyers are on desktop." Wrong. 50%+ of
5. **Vague error messages.** "An error occurred." "Invalid input." These
6. **Ignoring the empty state.** New users see a blank dashboard that says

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
