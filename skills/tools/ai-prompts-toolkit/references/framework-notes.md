# Ai Prompts Toolkit — Framework Notes

Operational reference for `ai-prompts-toolkit` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Anthropic — Prompt Engineering.** Separate instructions from data; specify
output format; define what to do when information is missing (return empty,
not guess).
- **Clay Claygent.** Web research agent — must require `source_url` on every
factual claim. Credit-heavy — use only after structured enrich fails.
- **SPICED (WbD).** Discovery and research prompts map to Situation, Pain,
Impact, Critical Event, Decision — not free-form summaries.
- **MEDDICC (Whyte).** Research prompts for enterprise deals extract evidence
for Metrics, Champion, Economic Buyer — score confidence 0/1/2.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the ai-prompts-toolkit deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **"Find their email" Claygent prompts.** 40–60% bounce from guessed patterns.
2. **Unbounded revise loops.** LLM iterates forever, burns credits. Fix: max 2
3. **No quality scorer between steps.** Bad drafts propagate. Fix: P05 score
4. **Prompt without suppression context.** AI contacts opted-out accounts.
5. **One prompt does everything.** Research + draft + send in one call = errors.

## Artifact Quality Criteria

- [ ] Every prompt has role, inputs, output format, constraints, missing-data rule
- [ ] Factual prompts require `source_url` in output
- [ ] Loops have explicit gates and max iteration counts
- [ ] Outbound loops include human review gate before send
- [ ] Prompts reference ICP/positioning from `gtm-context` — not generic SaaS
- [ ] Claygent prompts prohibit email pattern-guessing
- [ ] Reply loop maps to `reply-handling` categories

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/prompt-library.md` | Domain reference material |
| Deep-dive reference | `references/prompt-loop-patterns.md` | Domain reference material |
| Supporting template | `templates/prompt-loop-blueprint.md` | Supplemental worksheet |
| Supporting template | `templates/prompt-spec.md` | Supplemental worksheet |
