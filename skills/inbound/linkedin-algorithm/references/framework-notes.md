# Linkedin Algorithm — Framework Notes

Operational reference for `linkedin-algorithm` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

**Richard van der Blom (Just Connecting) — Algorithm Insights Report.** Annual
data study of LinkedIn organic mechanics, 7th edition (2026). Core structural
finding: LinkedIn moved from a **relationship graph to an interest graph** —
follower count no longer predicts reach; topic authority and per-post merit do.
Full findings, format rankings, and tactical tables →
`references/richard-van-der-blom-algorithm.md`.
**Adam Robinson (RB2B)** — proof case for algorithm-aligned founder
distribution: daily zero-click posts, hook discipline, and profile-link
conversion scaled RB2B to $5M ARR with LinkedIn as the only channel. Playbook →
`founder-brand` → `references/adam-robinson-founder-brand.md`.
**Chris Walker (Refine Labs)** — dark social context: most LinkedIn influence
is unmeasurable in attribution tools. Pair algorithm optimization with
self-reported attribution (`references/chris-walker-mental-models.md`).
**Jessie Lizak (Reveting)** — when feed posts are not enough and you need a
**weekly LinkedIn Live** as the content engine (WinsDay model): record
conversations, repurpose into clips/carousels/posts, prioritize relationships
over tricks. Full runbook → `linkedin-live-strategy` →
`references/jessie-lizak-linkedin-live.md`.
Report default: guest on Lives
often; Lizak's playbook for **hosting** when repurposing is disciplined.

## Process & Threshold Guardrails

- **Phase 1: Diagnose Before Changing Anything**: Follow the phase sequence and verify inputs before advancing.
- 1. Pull the last 90 days of posts into a sheet: format, length, links,
- 2. Separate platform-wide compression from personal decline. Van der Blom's
- 3. Flag reach killers: external links in body, 5+ hashtags, 5+ person tags,
- **Phase 2: Fix Format Mix**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Engineer Post Anatomy**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Work the Engagement Window**: Follow the phase sequence and verify inputs before advancing.
- 1. **Golden hour:** reply to every comment in the first 60-90 minutes —
- **Phase 5: Company Page and Employee Advocacy**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Optimizing for followers.** The interest graph killed follower-count
2. **Posting links in the body.** The single most common self-inflicted reach
3. **Long-form by default.** Dwell time is now combined with completion rate.
4. **Publishing AI-sounding content.** AI-generated text is measurably
5. **Treating engagement as optional.** Ignoring comments in the first hour
6. **Chasing every algorithm rumor.** The report debunks 20 LinkedIn myths

## Artifact Quality Criteria

- [ ] Baseline separates platform-wide compression from personal decline
- [ ] Every recommendation cites a report finding, not folklore
- [ ] Format mix includes document posts for save-worthy content
- [ ] No external links in post bodies; links moved to comments/profile
- [ ] Hashtags removed or capped; keywords written into body copy
- [ ] Golden-hour engagement routine scheduled, not aspirational
- [ ] 30-day remeasurement date set with the same metrics

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/adam-robinson-founder-brand.md` | Domain reference material |
| Deep-dive reference | `references/chris-walker-mental-models.md` | Domain reference material |
| Deep-dive reference | `references/jessie-lizak-linkedin-live.md` | Domain reference material |
| Deep-dive reference | `references/richard-van-der-blom-algorithm.md` | Domain reference material |
