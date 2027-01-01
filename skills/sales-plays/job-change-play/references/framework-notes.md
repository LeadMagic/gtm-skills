# Job Change Play — Framework Notes

Operational reference for `job-change-play` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

- **Winning by Design — SPICED** — Discovery framework — Situation, Pain, Impact, Critical Event, Decision; a champion's new role is the critical event.
- **UserGems — Champion tracking** — Track past buyers and users as they change companies and reach out in their first months, when they set new priorities.
- **LinkedIn Sales Navigator — Lead alerts** — Save champions as leads to get job-change alerts without manual monitoring.

## Process & Threshold Guardrails

- **Phase 1: Job Change Detection**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Old Company — Champion Replacement**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: New Company — New Role Outreach**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Sequence Architecture**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: CRM Hygiene**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Contacting Day 1 of the new role.** The first week is onboarding chaos — they're not evaluating tools. Fix: wait until Day 14-21 when they've surfaced what's broken and are assessing what they need.
2. **'Congrats on the new role' as the entire opener.** This wastes the warm permission a job change creates. Fix: bridge past success to new context — reference what they accomplished at the old company and connect it to challenges their new company likely faces.
3. **Forgetting the old company.** When a champion leaves, the replacement inherits a relationship they didn't build. Fix: reach out to the new contact within 5 days with account history, usage data, and an offer to help them look good during the transition.
4. **CRM records left stale.** A changed contact with old company data means outreach goes to dead email and pipeline attribution breaks. Fix: update contact records, create the new opportunity at the new company, and tag both records for appropriate follow-up.
5. **Treating every job change as equal.** A SDR moving to a new SDR role carries less buying power than a VP Sales moving to a CRO role. Fix: tier signals by seniority and function — exec moves get immediate personal outreach; IC moves get automated nurture.

## Artifact Quality Criteria

- [ ] Job change detection covers at least 4 sources: LinkedIn notifications, CRM enrichment triggers, Sales Navigator alerts, and monthly contact re-verification
- [ ] Old company champion replacement: new contact identified and reached within 5 days with account history transfer
- [ ] New company outreach: first touch at Day 14-21 (after onboarding chaos settles), not Day 1
- [ ] Sequence architecture: 7-day 3-touch sequence (email → LinkedIn → email with value-add) with Day 14+ fallback to standard nurture
- [ ] CRM hygiene: contact records updated (title, company, email), new opportunity created at new company, old company flagged for champion replacement
- [ ] Job change signals tiered by seniority: exec moves get immediate personal outreach, IC moves get automated nurture

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
