# Clay Toolkit — Framework Notes

Operational reference for `clay-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Clay.** Table-native enrichment: source → waterfall columns → formula → output.
Separate company and person tables; join on `domain`.
- **LeadMagic on Clay.** Default first step for email: Find (1 cr) → Verify (1 cr) →
Enrich Person (2 cr). Highest accuracy-per-credit for outbound tables. Load
`leadmagic-toolkit` for column wiring.
- **Pat Spielmann — Clay + enrichment outbound.** Signal table → LeadMagic waterfall →
validate → AI personalization column → sequencer push. Copy structure: Hook-Line-Sinker.
Canonical playbook → `references/pat-spielmann-outbound-copy.md`.
- **Clay University / GTME Pulse.** Production table patterns at scale.
- **ColdIQ.** Signal tables feed `clay-loops-toolkit` — not mixed into static tables.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the clay-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Flat enrichment (no waterfall).** One provider. Missed contacts stay missed.
2. **Credit burn on bad data.** Enriching 10,000 contacts with bad names/domains.
3. **No ICP filter before CRM push.** All contacts pushed to CRM. SDR team

## Artifact Quality Criteria

- [ ] All required sections complete
- [ ] Output matches the user's stated need
- [ ] No vague or unsupported claims
- [ ] Frameworks cited where applicable

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/gtm-table-blueprints.md` | Domain reference material |
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
| Supporting template | `templates/waterfall-config.md` | Supplemental worksheet |
