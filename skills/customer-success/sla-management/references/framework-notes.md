# Sla Management — Framework Notes

Operational reference for `sla-management` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **ITIL 4** — Service Level Management practice
- **Zendesk** — SLA Policy Design Guide
- **Intercom** — SLA and Business Hours Configuration
- **HDI** — Support Center Certification Standards

## Process & Threshold Guardrails

- **Phase 1: SLA Architecture**: Follow the phase sequence and verify inputs before advancing.
- 1. **First Response Time (FRT):** Time until a HUMAN acknowledges the ticket.
- 2. **Resolution Time:** Time until the issue is resolved. "Resolved" = customer
- **Phase 2: Tier-Based SLAs**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Escalation Paths**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Business Hours and Coverage**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: SLA Performance Dashboard**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Overpromising SLAs.** "We respond in 15 minutes to everyone" with a 2-person
2. **P1 inflation.** "The dashboard font is ugly" marked P1 by an enterprise
3. **No after-hours clock pause.** P3 ticket at 11pm Friday with "4-hour FRT"
4. **Auto-replies counting as FRT.** "We've received your request" is not a
5. **No escalation automation.** Agent forgets to escalate at 50% SLA. Ticket
6. **SLA breaches without follow-up.** A breached SLA without customer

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
