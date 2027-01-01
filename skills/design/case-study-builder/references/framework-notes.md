# Case Study Builder — Framework Notes

Operational reference for `case-study-builder` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Before-After-Bridge copy formula** — Structure the story as the customer's situation before, the result after, and the product as the bridge between them.
- **Joanna Wiebe (Copyhackers) — Voice-of-customer copy** — Quote the customer's own words for the problem and result; interview transcripts beat marketing paraphrase.
- **Nielsen Norman Group — How users read on the web** — Readers scan in an F-pattern, so lead with the metric, use subheads, and keep proof in the first screen.

## Process & Threshold Guardrails

- **Phase 1: Information Gathering**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Structure**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Writing Guidelines**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Approval and Distribution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **No metrics.** "They love our product" is a testimonial, not a case study.
2. **Marketing language in quotes.** "We leveraged their industry-leading solution"
3. **Too many results.** 3-4 metrics max. Pick the strongest ones. More
4. **No customer approval.** Never publish a case study without written
5. **One format for everything.** Sales needs a 1-pager. Marketing needs a

## Artifact Quality Criteria

- [ ] Specific, named metrics (not "improved efficiency")
- [ ] Customer quote in their words (not marketing language)
- [ ] Challenge → Solution → Results structure
- [ ] Customer name and logo included (with permission)
- [ ] 1-page version scannable in 30 seconds
- [ ] Full version has implementation detail
- [ ] Customer has approved final text
- [ ] CTA present on both versions

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
