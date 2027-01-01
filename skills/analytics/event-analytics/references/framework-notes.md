# Event Analytics — Framework Notes

Operational reference for `event-analytics` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Segment** — Customer Data Platform (CDP) and event taxonomy
- **Amplitude** — Behavioral analytics and event design
- **Mixpanel** — Product analytics and event-based reporting
- **Intercom** — Event-driven messaging and automation
- **Avo** — Event taxonomy and governance
- **Snowplow** — Open-source event pipeline

## Process & Threshold Guardrails

- **Phase 1: Event Taxonomy Design**: Follow the phase sequence and verify inputs before advancing.
- 1. **Identify:** Who is the user? `identify(userId, traits)`
- 2. **Track:** What did they do? `track(eventName, properties)`
- 3. **Page:** What page did they view? `page(name, properties)`
- 4. **Group:** What account/workspace are they in? `group(groupId, traits)`
- **Phase 2: Implementation Strategy**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: System-Specific Event Analytics**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Event-Driven GTM Automation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Event Governance**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Tracking everything.** 500 events, 50 properties each, no one knows what
2. **Inconsistent naming.** `signed_up`, `userSignup`, `Sign Up Completed` all
3. **Client-side only tracking.** Ad blockers block client-side tracking
4. **No group/account context for B2B.** Events tracked to individual users
5. **PII in event properties.** `email: "person@example.com"` in event properties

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
