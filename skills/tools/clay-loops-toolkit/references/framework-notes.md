# Clay Loops Toolkit — Framework Notes

Operational reference for `clay-loops-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Clay Loops.** Recurring: SOURCE → MONITOR → ENRICH (conditional) → ACTION.
Re-runs on schedule or when monitor column detects change.
- **LeadMagic on Clay.** Default waterfall for loops: Find Email (1 cr) → Verify
(1 cr) → Enrich Person (2 cr) on `signal_detected = true` only. Job Change
detection column for `SIG-02` loops (`leadmagic-job-change`).
- **ColdIQ Signal-to-Action.** One signal → one play → one template. Never mix
funding and job change in one loop.
- **Winning by Design SPICED.** Signal = Critical Event. Required on every routed
row: `why_now`, `source_url`, `signal_type`, `signal_date`.
- **GTME Pulse.** Separate monitor table from enrich/action tables — credit control.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the clay-loops-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Enrich all rows.** Burns credits. Fix: conditional enrich on monitor.
2. **Skip LeadMagic verify.** Bounces destroy domain rep. Fix: verify gate.
3. **Mixed signals.** One loop for funding + hiring. Fix: separate loops.
4. **Stale triggers.** 6-month-old funding. Fix: `signal_date` < 14 days.
5. **Claygent for email in loops.** Expensive + risky. Fix: LeadMagic waterfall;
6. **No action routing.** Alerts pile up. Fix: score → CRM task → owner.

## Artifact Quality Criteria

- [ ] One signal type per loop
- [ ] Monitor columns are cheap; enrich only on `signal_detected = true`
- [ ] LeadMagic Verify gate before sequencer or CRM outbound
- [ ] `why_now`, `source_url`, `signal_date` on every routed row
- [ ] Suppression check before any send action
- [ ] Signal age filter (14d funding/job change)
- [ ] Matching play skill referenced for message template
- [ ] Credit cap documented per row and monthly

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/leadmagic-waterfall.md` | Domain reference material |
| Deep-dive reference | `references/loop-catalog.md` | Domain reference material |
| Supporting template | `templates/loop-blueprint.md` | Supplemental worksheet |
| Supporting template | `templates/routing-matrix.md` | Supplemental worksheet |
