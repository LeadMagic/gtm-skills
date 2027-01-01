# Sending Platforms — Framework Notes

Operational reference for `sending-platforms` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following:
- **Smartlead Documentation** — Official documentation on sequence configuration,
category-based reply handling, master inbox (Unibox), API, and deliverability
features. Smartlead's category-based reply classification and auto-responder
system is the most sophisticated in the market.
- **Instantly Documentation** — Official docs on campaign management, warmup
pool, Deliverability Score, and analytics. Instantly has the largest warmup
pool and the most mature warmup infrastructure.
- **Salesforge Documentation** — Official docs on AI-powered personalization,
mailbox management, and deliverability. Salesforge's AI copywriting and
personalization features are unique in the market.
- **Apollo.io Documentation** — Official docs on sequences, data enrichment,
and CRM integration. Apollo is unique in combining a B2B database with a
sending platform, making it a one-stop shop for prospecting + outreach.
- **ColdIQ — Platform Reviews and Benchmarks** — Independent testing data
comparing deliverability, features, and user experience across platforms.
ColdIQ's head-to-head tests inform the deliverability comparison section.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Daily sending volume:** How many emails per day total? Per mailbox?
- 2. **Number of mailboxes:** How many sending mailboxes are currently set up
- 3. **Monthly budget per seat:** What's the acceptable cost per user/SDR?
- 4. **CRM:** Which CRM do you use (Salesforce, HubSpot, Attio, Pipedrive, none)?
- 5. **SDR team structure:** How many SDRs? Will they use the sending platform
- 6. **Technical capability:** Is there someone who can handle API integrations
- 7. **AI needs:** Do you need AI-powered copywriting, personalization, or reply
- **Phase 2: Research**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Choosing based on features, not deliverability.** A platform with AI
2. **Underestimating switching costs.** Migrating between platforms mid-campaign
3. **Choosing Apollo for the database, not the sending.** Apollo's B2B database
4. **Ignoring CRM integration depth.** "HubSpot integration" means different
5. **Scaling linearly with per-sender pricing.** Smartlead and Instantly
6. **Not testing deliverability before migrating.** Before committing to a
7. **Choosing Salesforge for AI copy without human review.** AI-generated

## Artifact Quality Criteria

- [ ] Have you verified current pricing on each platform's website?
- [ ] Is the recommendation justified for the user's specific volume, team
- [ ] Have you addressed ALL four major platforms in the comparison?
- [ ] Does the setup checklist include DNS configuration, mailbox connection,
- [ ] Is the migration plan (if applicable) safe for mid-sequence prospects?
- [ ] Are cost projections complete and based on verified current pricing?
- [ ] Are platform weaknesses honestly stated, not glossed over?
- [ ] Does the risk section address the specific downside of the recommended
- [ ] Is the decision matrix applied to the user's specific scenario?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/deliverability-primer.md` | Domain reference material |
| Deep-dive reference | `references/platform-comparison.md` | Domain reference material |
