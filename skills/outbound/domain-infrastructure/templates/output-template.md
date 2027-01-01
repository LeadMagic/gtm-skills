# Domain Infrastructure — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

```markdown
# Domain Infrastructure Plan for [Company]

## Output Artifact Details

Use `references/output-artifacts.md` for the full capacity calculation, domain inventory, mailbox inventory, DNS examples, inbox rotation schedule, monitoring configuration, scaling plan, and cost summary. The main output must summarize final counts, DNS records, monitoring thresholds, owner, and rollout dates.

## Quality Check

Before delivering, verify:

- [ ] Is the primary business domain completely excluded from cold sending?
- [ ] Are 3-5 secondary domains planned (or scaled proportionally to volume)?
- [ ] Are there 2-3 mailboxes per domain maximum?
- [ ] Is the daily volume per mailbox set to 30-50 (recommended 40)?
- [ ] Are domain names professional and not spam-signaling?
- [ ] Is WHOIS privacy enabled on all domains?
- [ ] Are DNS records provided in copy-paste format for each domain?
- [ ] Does DMARC start in monitoring mode (`p=none`)?
- [ ] Is there a custom tracking domain configured per domain?
- [ ] Is Google Postmaster Tools registration included?
- [ ] Is blacklist monitoring set up?
- [ ] Is the cost projection complete and realistic?
- [ ] Is the scaling plan defined with trigger conditions?
- [ ] Are 2FA and app passwords configured for all mailboxes?

## Common Pitfalls

1. **Sending from the primary domain.** This is the cardinal sin of domain
   infrastructure. A single spam complaint on the primary domain takes down
   all corporate and transactional email. Never, under any circumstances,
   send cold email from your primary domain.

2. **Too few domains.** Running all mailboxes on a single domain means one
   reputation event kills all sending capacity. 3 domains is the minimum
   for production outbound. 5 is better for volume above 300/day.

3. **Too many mailboxes per domain.** When one mailbox on a domain gets
   flagged for spam, the domain reputation drops — affecting every mailbox
   on that domain. Limiting to 2-3 per domain contains the blast radius.

4. **Spammy mailbox names.** `email-marketing@`, `sales-outreach@`, `cold1@`
   — inbox providers flag these patterns. Use professional,
   human-looking email addresses.

5. **No WHOIS privacy.** Matching WHOIS registrant info across domains
   creates an easily identifiable pattern that inbox providers can use to
   link your domains. A reputation hit on one domain can cascade.

6. **Sending from brand-new domains.** A domain registered yesterday and
   sending cold email today is a strong spam signal. Inbox providers track
   domain age. 2 weeks minimum before sending, 90+ days ideal.

7. **No tracking domain customization.** Using the sending platform's
   default tracking domain puts your deliverability at the mercy of every
   other user on that shared domain. A spammer on the shared domain
   damages your reputation.

8. **No monitoring before sending.** Setting up domains and mailboxes without
   simultaneously setting up Google Postmaster Tools, SNDS, and blacklist
   monitoring means you're flying blind. You won't know deliverability is
   broken until open rates collapse.

9. **Rotating prospects across mailboxes mid-sequence.** Moving a prospect
   from mailbox A to mailbox B in the middle of a sequence breaks thread
   context, resets engagement history, and looks suspicious. Each prospect
   stays with one mailbox for the entire sequence.

10. **Ignoring DNS propagation time.** DNS changes can take up to 48 hours
    to propagate globally. Always verify DNS records after 48 hours. Never
    start sending immediately after adding DNS records.

## Provider Decision Matrix

Use `references/provider-decision-matrix.md` when the task requires provider comparison. Keep the primary output focused on the chosen provider, DNS records, inbox allocation, and monitoring plan.

## Execution Artifacts

- `references/framework-notes.md` — Framework index and authority routing
- `templates/output-template.md` — Deliverable shell for agent output
- `scripts/check-output.py` — Lightweight deliverable validator
- `references/eric-nowoslawski-outbound.md` — Inbox/domain ratio, backup capacity, scale math (Eric Nowoslawski)
- `references/deliverability-primer.md` — Deliverability fundamentals
- `references/output-artifacts.md` — Extended output tables and inventories
- `references/provider-decision-matrix.md` — Mailbox provider comparison

## Related Skills

- `email-deliverability` — adjacent workflow to use before or after this skill
- `sending-platforms` — adjacent workflow to use before or after this skill
- `cold-email-strategy` — adjacent workflow to use before or after this skill
- `technical-seo` — adjacent workflow to use before or after this skill
```

## Frameworks Applied
- **ColdIQ Multi-Channel Cadence**
- **Eric Nowoslawski Cold Email Infrastructure**
- **Eric Nowoslawski 1:1 Backup Inbox Strategy**
- **Jed Mahrle Practical Prospecting**
- **Google Bulk Sender Guidelines**

## Quality Check
Before delivering, verify:
- [ ] Is the primary business domain completely excluded from cold sending?
- [ ] Are 3-5 secondary domains planned (or scaled proportionally to volume)?
- [ ] Are there 2-3 mailboxes per domain maximum?
- [ ] Is the daily volume per mailbox set to 30-50 (recommended 40)?
- [ ] Are domain names professional and not spam-signaling?
- [ ] Is WHOIS privacy enabled on all domains?
- [ ] Are DNS records provided in copy-paste format for each domain?
- [ ] Does DMARC start in monitoring mode (`p=none`)?
- [ ] Is there a custom tracking domain configured per domain?
- [ ] Is Google Postmaster Tools registration included?
- [ ] Is blacklist monitoring set up?
- [ ] Is the cost projection complete and realistic?
- [ ] Is the scaling plan defined with trigger conditions?
- [ ] Are 2FA and app passwords configured for all mailboxes?

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
