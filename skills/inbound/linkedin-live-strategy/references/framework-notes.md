# Linkedin Live Strategy — Framework Notes

Operational reference for `linkedin-live-strategy` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

**Jessie Lizak (Reveting) — livestream content engine.** Public thesis:
livestreaming is a **conversation**, not a broadcast — real-time feedback,
relationship depth, and a repurposing flywheel (Live → podcast → clips → posts).
Reveting runs 10+ B2B livestream shows; WinsDay is the flagship weekly format.
Full playbooks, checklists, and repurposing tables →
`references/jessie-lizak-linkedin-live.md`.
**Richard van der Blom (Just Connecting) — feed context.** Document carousels
still top feed reach (~1.39x); Live is heavy to host but generates clip and
carousel raw material. Golden-hour comment discipline applies to live teasers
and replay posts. Load `linkedin-algorithm` for link/hashtag/AI-voice rules on
repurposed posts.
**Chris Walker (Refine Labs) — attribution.** Live pipeline often shows up as
dark social (DMs, "I saw your Live"). Pair show metrics with self-reported
source fields in CRM.

## Process & Threshold Guardrails

- **Phase 1: Decide If Hosting Is Worth It**: Follow the phase sequence and verify inputs before advancing.
- 1. **Guest-first test (2-4 weeks):** Appear on 2-3 others' Lives; clip best moments
- 2. **Host if:** founder/exec is the brand, content ops are thin, or you can assign
- 3. **Kill if:** no one will own weekly prep + repurposing — one-off Lives waste effort.
- **Phase 2: Design the Show (WinsDay Pattern)**: Follow the phase sequence and verify inputs before advancing.
- 1. Pick a **recurring slot** (e.g., Wednesday noon) — consistency beats perfection.
- 2. Name the show with an ICP keyword (marketing, RevOps, data, etc.).
- 3. Choose format: solo wins, executive interview, customer spotlight, or panel.
- **Phase 3: Pre-Live Promotion**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Live Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Treating Live as a one-off webinar.** Without weekly cadence, the algorithm
2. **Over-production paralysis.** Lizak's origin story started with CEO
3. **Skipping repurposing.** One Live without clips and carousels leaves feed
4. **Monologue mode.** Ignoring live chat wastes the format's trust advantage.
5. **Pitch theater.** Product demos dressed as conversations kill comment depth.
6. **AI voice on repurposed posts.** Draft with AI, edit for human voice — AI-sounding
7. **Measuring only viewer count.** Comment quality, DMs, and 30-day meetings

## Artifact Quality Criteria

- [ ] Hosting decision documents guest-first alternative if applicable
- [ ] Weekly cadence locked with owner for prep + repurposing
- [ ] Pre-live promotion avoids external links in teaser posts
- [ ] Repurposing plan lists at least clips + carousel + 2 text posts per Live
- [ ] Golden-hour engagement assigned for live, replay, and clip posts
- [ ] Dark social / self-reported attribution field defined in CRM
- [ ] Cross-check feed posts against `linkedin-algorithm` reach rules

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/jessie-lizak-linkedin-live.md` | Domain reference material |
