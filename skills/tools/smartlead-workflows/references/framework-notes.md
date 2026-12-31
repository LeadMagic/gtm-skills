# Smartlead Workflows — Framework Notes

Operational reference for `smartlead-workflows` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Smartlead Help Center** — Connect mailboxes, enable warmup, set per-mailbox limits and rotation, and route replies to the master inbox.
- **Eric Nowoslawski — Cold email infrastructure** — Cold email infra at scale — 2 inboxes/domain, backup inboxes, Creative Ideas testing.
- **Google and Yahoo — Bulk sender requirements (2024)** — Authenticate with SPF, DKIM, and DMARC, keep spam complaints below 0.3%, and honor unsubscribes quickly.

## Process & Threshold Guardrails

- **Phase 1: Infrastructure Setup**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Campaign Creation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: AI Reply Categorization**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: A/B Testing**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Analytics & Optimization**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Skipping research.** Building output without understanding the specific context. Fix: always gather required inputs before producing deliverables.
2. **Generic output.** "Improve your process" without concrete steps. Fix: every recommendation must include a specific action, timeline, and owner.
3. **Missing framework citations.** Advice without named authorities. Fix: ground every recommendation in a cited framework from a recognized authority.

## Artifact Quality Criteria

- [ ] All required sections are complete
- [ ] Output matches the user's stated need
- [ ] Named frameworks are cited for key recommendations
- [ ] No vague claims — every recommendation has a specific action
- [ ] Deliverable is ready for operational use, not just conceptual

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/clay-enrollment-handoff.md` | Domain reference material |
| Deep-dive reference | `references/cli-workflow-patterns.md` | Domain reference material |
| Deep-dive reference | `references/eric-nowoslawski-outbound.md` | Domain reference material |
| Deep-dive reference | `references/gtm-experts-outbound-index.md` | Domain reference material |
| Deep-dive reference | `references/leadmagic-waterfall.md` | Domain reference material |
