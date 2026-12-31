# Yc Ecosystem — Framework Notes

Operational reference for `yc-ecosystem` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Y Combinator — Startup School** — Use YC's free curriculum on idea validation, launching, and fundraising to prepare before applying.
- **Paul Graham — Do Things That Don't Scale** — Recruit early users by hand and over-serve them before automating acquisition.
- **Michael Seibel (YC) — Launch early, talk to users** — Launch before you feel ready and iterate on user conversations; YC measures progress, not polish.

## Process & Threshold Guardrails

- Define scope, ICP/segment, and baseline metrics before drafting the yc-ecosystem deliverable.
- Separate diagnostic evidence from execution recommendations so every action is auditable.
- Quantify target thresholds, owners, and review cadences before handoff.

## Common Pitfalls to Prevent

1. **Applying the night before.** Your first draft is never your best. YC
2. **Marketing language in the application.** "We're revolutionizing the
3. **Scripted video.** Reading a teleprompter or memorized script = instant
4. **No traction, no problem.** "We have an idea and a Figma mockup." YC
5. **Ignoring YC resources if not applying.** YC Startup School, the YC
6. **Not doing Demo Day prep until month 3.** Your 1-minute pitch needs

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
