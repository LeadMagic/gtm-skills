# Meeting Prep — Framework Notes

Operational reference for `meeting-prep` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Winning by Design — SPICED.** Situation, Pain, Impact, Critical Event,
Decision — progressive discovery in Connect and Discovery stages. Critical
Event is the urgency gate: no CE, no timeline.
- **Keenan — Gap Selling.** Problem Centric™ discovery: map Current State
(situation, problem, impact, root cause, emotions) → Future State → Gap.
Spend ~25% of cycle on diagnosis; build Problem Identification Chart before
calls. Anti-pattern: **happy ears** — validate impact, don't assume yes.
Full playbook → `references/keenan-gap-selling.md`.
- **Andy Whyte — MEDDICC (MEDDICC.com).** Seven dimensions scored 0/1/2 with
evidence: Metrics, Economic Buyer, Decision Criteria, Decision Process,
Identify Pain, Champion, Competition. "Always Be Qualifying" — re-score after
every interaction. Champion must pass four tests before Proposal.
- **Force Management — MEDDICC Methodology.** Source framework for enterprise
qualification; Whyte's scorecard operationalizes it for deal inspection.
- **Huthwaite — SPIN.** Question flow for conversational discovery — complements
SPICED, does not replace it.
- **Challenger — Teach-Tailor-Take Control.** Lead with insight, not interrogation.
### SPICED + MEDDICC — how they work together
| Call Type | Lead With | Score With |
|---|---|---|
| First discovery | SPICED + Gap Selling (current state) | Light MEDDICC (note gaps) |
| Second+ meeting | SPICED gaps + Gap (future state) | Full MEDDICC scorecard |
| Pre-proposal / exec | Economic buyer prep | MEDDICC must be ≥10/14 |
| Deal review (internal) | — | MEDDICC evidence inspection |

## Process & Threshold Guardrails

- **Phase 1: Account Research (5 min)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Attendee Research**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: SPICED Question Bank (Discovery Calls)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: MEDDICC Question Bank (Qualification Calls)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Andy Whyte — Champion Test**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: MEDDICC Gap Analysis (Active Deals)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 7: Competitive Context**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **MEDDICC as a discovery script.** Running all seven dimensions on a first call
2. **Champion = friendly contact.** Enthusiasm without power is score 1, not 2.
3. **Vendor-defined Metrics.** "You'll save 30%" is not M=2. Fix: buyer must
4. **Ignoring status quo as Competition.** "No competitors" still has a competitor:
5. **SPICED and MEDDICC in separate silos.** Reps capture Impact in SPICED notes

## Artifact Quality Criteria

- [ ] Account and attendee research current (last 30 days)
- [ ] Questions tailored to account — not generic templates
- [ ] SPICED questions included for discovery; MEDDICC for qualification deals
- [ ] Champion test applied if a champion is claimed
- [ ] MEDDICC gaps listed for active deals with target score for this meeting
- [ ] Brief readable in 60 seconds
- [ ] SPICED and MEDDICC map to same CRM fields — no conflicting data capture

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/experts.md` | Domain reference material |
| Deep-dive reference | `references/keenan-gap-selling.md` | Domain reference material |
