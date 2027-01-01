# Clay Automation — Framework Notes

Operational reference for `clay-automation` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

Clay workflow design follows patterns from DAMA-DMBOK data-quality dimensions,
Ziellab (3 separate waterfalls: company, email, phone), and GTME Pulse
(10 production templates tested at $5M-$100M ARR companies).
The core principle: Clay is a routing engine, not a CRM. Enriched data
lives in your CRM; Clay processes it en route.
- **Eric Nowoslawski — Crawl Walk Run (Growth Engine X).** Roll out Clay
automation in phases: **Crawl** — manual campaigns for 5–10 companies (no AI);
**Walk** — system prompt with business context + manual examples, review first
50 outputs; **Run** — automate in Clay → Smartlead/SEP with Supabase for block
lists. Default campaign type: **Creative Ideas** (3 constrained capabilities per
prospect). Playbook → `references/eric-nowoslawski-outbound.md`.

## Process & Threshold Guardrails

- **Phase 1: Table Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Waterfall Configuration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Claygent Configuration**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: CRM Push**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Credit Optimization**: Follow the phase sequence and verify inputs before advancing.
- 1. **Qualify first, enrich deep later.** Run ICP filters before expensive
- 2. **Credit caps per row.** Set max 5-6 credits per row. If a contact
- 3. **Native integrations over HTTP API.** Clay's native provider integrations

## Common Pitfalls to Prevent

1. **One giant table.** Combining company and person data wastes credits
2. **Enriching before filtering.** Running $0.15-0.40/contact enrichment on
3. **Claygent guessing emails.** Without explicit "do not guess" instructions,
4. **Two-way CRM sync.** Clay-to-CRM should be one direction. CRM-to-Clay
5. **Clay as permanent storage.** Clay is a workspace. Push to CRM, archive
6. **No credit caps.** Without caps, a single row can chew through 15+ credits.

## Artifact Quality Criteria

- [ ] Company and person tables separated
- [ ] Waterfalls configured with conditional fallback logic
- [ ] Claygent prompts explicitly prohibit guessing
- [ ] CRM push uses clay_status property gating
- [ ] Credit caps set per row
- [ ] Test batch (50 rows) validated before scaling

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/automation-playbook-index.md` | Domain reference material |
| Deep-dive reference | `references/eric-nowoslawski-outbound.md` | Domain reference material |
| Deep-dive reference | `references/gtm-automation-expert-playbook.md` | Domain reference material |
