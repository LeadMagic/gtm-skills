# One Pager Builder — Framework Notes

Operational reference for `one-pager-builder` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **AIDA (Attention, Interest, Desire, Action)** — Order the page from hook to proof to call to action so it reads top-down in under a minute.
- **Robert Cialdini — Influence** — Influence principles — reciprocity, social proof, authority in copy.
- **Nielsen Norman Group — How users read on the web** — Readers scan; use headings, short bullets, and one visual so the page works at a glance.

## Process & Threshold Guardrails

- **Phase 1: Variant Selection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Content Structure**: Follow the phase sequence and verify inputs before advancing.
- 1. **Problem statement** — one sentence. Use the prospect's language.
- 2. **Solution** — what you do and how. 3 key benefits, not 10.
- 3. **3 differentiators** — why you vs alternatives. Specific, provable.
- 4. **Proof point** — one strong metric or customer quote. Not five weak ones.
- 5. **CTA** — clear next step with specific contact person.
- **Phase 3: Design Principles**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Variant-Specific Templates**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Two pages pretending to be one.** If it takes 5 minutes to read, it's
2. **Feature list, not benefit list.** "10GB storage" → "Store 50,000 files
3. **No CTA.** What should they do after reading? Visit a URL? Book a call?
4. **Generic differentiators.** "Industry-leading" means nothing. "Only solution
5. **person@example.com as contact.** A one-pager with a generic email address

## Artifact Quality Criteria

- [ ] Fits on one physical page (not two pages crammed)
- [ ] Scannable in 30 seconds — bold headers visible, bullets short
- [ ] Problem stated in customer language, not marketing copy
- [ ] Differentiators are specific and provable
- [ ] CTA is clear — one action, not three
- [ ] Contact is a specific person, not info@
- [ ] Brand colors and logo placement noted
- [ ] Variant-appropriate sections included (champion email, trade show QR)

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
