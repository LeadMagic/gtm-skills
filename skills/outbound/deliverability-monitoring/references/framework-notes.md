# Deliverability Monitoring — Framework Notes

Operational reference for `deliverability-monitoring` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **M3AAWG (Messaging, Malware, Mobile Anti-Abuse Working Group)** — Industry best practices for email deliverability. M3AAWG publishes the authoritative guidance on complaint thresholds, authentication requirements, and sender reputation management that major mailbox providers (Google, Microsoft, Yahoo) implement.
- **Google Postmaster Tools** — Official Gmail deliverability data including IP reputation, domain reputation, spam rate, authentication status, and delivery errors. Google's February 2024 sender requirements (mandatory SPF/DKIM/DMARC, <0.3% spam complaint rate) are the new baseline.
- **Microsoft SNDS (Smart Network Data Services)** — Outlook/Hotmail deliverability data including spam complaint rates, trap hits, and delivery status by IP. Microsoft's filtering is distinct from Google's — a domain can be fine with Gmail and blocked by Microsoft.
- **Validity (Return Path)** — Inbox placement measurement across global mailbox providers. Seed-list-based testing confirms whether emails reach inbox, spam, or are missing entirely. Industry standard for placement benchmarking.
- **DMARC.org** — DMARC specification and aggregate report format (rua). DMARC reports are XML files sent by receiving mail servers showing authentication results for every email claiming your domain — the only way to detect unauthorized domain use.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Domain inventory**: List all sending domains (primary + secondary cold outreach domains). How many total? How many mailboxes per domain?
- 2. **Sending volume**: Current daily send volume per domain and per mailbox. Total sends in the last 30 days.
- 3. **Sending platform**: Which platform(s) are being used? (Smartlead, Instantly, Salesforge, Apollo, custom SMTP?)
- 4. **Observed issues**: What deliverability problems have been noticed? (High bounce rate, low open rates, spam complaints, specific domains bouncing you, blacklisting?)
- 5. **Recent changes**: Any changes in the last 30 days? (New domain added, volume increased, sequence changed, new sending platform, DNS changes?)
- 6. **Monitoring access**: Do you have Google Postmaster Tools and Microsoft SNDS set up? Is DMARC reporting email configured? Credentials or access needed?
- 7. **Bounce data availability**: Can you export bounce data from your sending platform for the last 30-90 days?
- **Phase 2: DNS Authentication Audit**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Bounce Rate Analysis**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Monitoring only bounce rate.** Bounce rate tells you about list quality, not reputation. A domain can have 0% bounce rate and 100% spam placement. Always combine bounce tracking with spam placement testing and blacklist monitoring. Bounce rate is necessary but insufficient.
2. **Ignoring Google Postmaster Tools.** Google delivers to approximately 50% of B2B inboxes. If you're not monitoring Google Postmaster Tools, you're flying blind on half your deliverability. Setup takes 5 minutes (DNS TXT verification). The data is free and authoritative — it comes directly from Google.
3. **Reacting instead of trending.** Blacklistings don't happen instantly — complaint rates rise over days to weeks before listing. Monitoring trends (rising complaints, declining open rates by provider, increasing block rates) lets you intervene before blacklisting occurs. Set trend-based alerts, not just threshold-based ones.
4. **Treating all blacklists equally.** Spamhaus SBL listing will cripple deliverability immediately. A listing on a minor blacklist with few downstream consumers may have zero impact. Prioritize remediation based on blacklist impact, not just listing count. Better to be on 3 minor blacklists than 1 Spamhaus listing.
5. **DMARC `p=reject` without understanding forwarding impact.** Moving to `p=reject` before analyzing forwarding patterns will break legitimate email delivery through mailing lists, forwarding services, and some corporate email forwarding rules. Analyze DMARC reports for at least 30 days at `p=none` before considering stricter policies.
6. **Not isolating cold sending domains.** Using the same domain for cold outreach and transactional email means a reputation hit from cold outreach takes down password resets, invoices, and product notifications. This is the single most common deliverability catastrophe. Always separate sending domains by purpose.
7. **Misdiagnosing low open rates.** Low open rates can be caused by spam placement (invisible to open tracking), image blocking (open pixel doesn't load), Apple Mail Privacy Protection (pre-fetches all images, inflating open rates), or genuinely uninterested recipients. Cross-reference with click rates, reply rates, and seed-list tests to determine actual cause.

## Artifact Quality Criteria

- [ ] Have all sending domains been audited for SPF, DKIM, and DMARC?
- [ ] Is bounce data categorized by type (hard, soft, block) and by domain/provider?
- [ ] Have blacklist checks been run against all major blacklists (Spamhaus, Barracuda, SpamCop, etc.)?
- [ ] Is DMARC report analysis identifying unauthorized senders and spoofing?
- [ ] Are alert thresholds clearly defined with specific numeric triggers?
- [ ] Does the dashboard include trend data (not just point-in-time)?
- [ ] Are delisting procedures documented for any active blacklist entries?
- [ ] Would an email deliverability specialist find this monitoring coverage comprehensive?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
