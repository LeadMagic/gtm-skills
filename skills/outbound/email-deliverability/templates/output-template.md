# Email Deliverability — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

```markdown
# Deliverability Setup Plan for [Company]

## Output Artifact Details

Use `references/output-artifacts.md` for the full audit, DNS configuration, warmup schedule, monitoring dashboard, incident response plan, and quarterly audit checklist. The main output must summarize current risk, DNS status, ramp schedule, alert thresholds, and owner.

## Quality Check

Before delivering, verify:

- [ ] Are SPF, DKIM, DMARC records provided in copy-paste format?
- [ ] Does SPF use `-all` (hard fail), not `~all`?
- [ ] Is DKIM using 1024-bit minimum (2048-bit recommended)?
- [ ] Does DMARC start with `p=none` and plan to progress to `p=reject`?
- [ ] Is the warmup schedule 2-4 weeks with per-week volume targets?
- [ ] Does the plan NEVER recommend sending cold from the primary domain?
- [ ] Are bounce thresholds clear (target <2%, warning 2-5%, critical >5%)?
- [ ] Are complaint thresholds clear (target <0.1%, critical >0.3%)?
- [ ] Is Google Postmaster Tools registration included?
- [ ] Is blacklist monitoring included with specific blacklists named?
- [ ] Does the incident response plan have time-based escalation steps?
- [ ] Is there a quarterly audit checklist?
- [ ] Are unsubscribe requirements specified (CAN-SPAM 10-business-day floor, GDPR, and RFC 8058 one-click headers honored within 48h for bulk mail)?
- [ ] Is email validation mentioned but NEVER described internally?

## Common Pitfalls

1. **Sending cold email from the primary business domain.** One spam
   complaint, one blacklisting event, and your transactional emails
   (password resets, invoices, customer notifications) are broken.
   This is the #1 deliverability mistake and it is catastrophic when
   it happens. Always use secondary domains for cold outreach.

2. **Skipping warmup.** A new domain sending 50 emails on Day 1 gets
   flagged within 48 hours. Google and Microsoft's algorithms interpret
   sudden volume from a new domain as spam behavior. No amount of
   authentication quality overrides the volume pattern.

3. **Soft DMARC (`p=none`) forever.** Many teams set `p=none` and never
   progress to enforcement. This is better than nothing but leaves the
   domain vulnerable to spoofing. Have a plan to reach `p=reject` within
   8 weeks of clean monitoring.

4. **Ignoring bounce rate creep.** A bounce rate that creeps from 1% to 3%
   over months is easy to miss because it's gradual. But inbox providers
   catch it. Set a weekly bounce rate review and a hard alert at 3%.

5. **No email verification before sending.** Every unverified address in a
   sequence is a potential bounce. Bounces above 5% trigger spam filtering
   at Google and Microsoft, and recovery takes weeks. Always verify before
   sending.

6. **Warmup-only via platform networks.** The automated warmup networks
   (warmup pools) are known to inbox providers. They're a supplement, not
   a replacement. Real engagement from real, diverse contacts builds
   stronger reputation than automated warmup alone.

7. **No DMARC reporting.** Without `rua` reports, you don't know who is
   sending on your behalf. You won't catch spoofing attempts, gradual
   DKIM alignment failures, or misconfigured third-party senders until
   they cause a deliverability crisis.

8. **Too many mailboxes per domain.** When one mailbox on a domain gets
   flagged for spam, it affects the domain reputation — which affects
   all mailboxes on that domain. Limit to 2-3 mailboxes per domain to
   contain blast radius.

## Sending Limits Reference

Use `references/sending-limits-reference.md` for provider-specific sending limits. Keep the primary output focused on safe ramping, monitoring thresholds, DNS auth, and incident response.

## Execution Artifacts

- `references/framework-notes.md` — Framework index and authority routing
- `templates/output-template.md` — Deliverable shell for agent output
- `scripts/check-output.py` — Lightweight deliverable validator
- `references/eric-nowoslawski-outbound.md` — Infra at scale, backup inbox strategy, volume escalation rules (Eric Nowoslawski)
- `references/bounce-complaint-procedures.md` — Bounce and complaint handling SOP
- `references/deliverability-primer.md` — Deliverability fundamentals
- `references/output-artifacts.md` — Extended output tables and inventories
- `references/sending-limits-reference.md` — Provider sending limits reference

## Related Skills

- `domain-infrastructure` — adjacent workflow to use before or after this skill
- `sending-platforms` — adjacent workflow to use before or after this skill
- `cold-email-strategy` — adjacent workflow to use before or after this skill
- `campaign-analytics` — adjacent workflow to use before or after this skill
```

## Frameworks Applied
- **ColdIQ Multi-Channel Cadence**
- **Eric Nowoslawski Cold Email Infrastructure**
- **Eric Nowoslawski 1:1 Backup Inbox Strategy**
- **Jed Mahrle Practical Prospecting**
- **Google Bulk Sender Guidelines**

## Quality Check
Before delivering, verify:
- [ ] Are SPF, DKIM, DMARC records provided in copy-paste format?
- [ ] Does SPF use `-all` (hard fail), not `~all`?
- [ ] Is DKIM using 1024-bit minimum (2048-bit recommended)?
- [ ] Does DMARC start with `p=none` and plan to progress to `p=reject`?
- [ ] Is the warmup schedule 2-4 weeks with per-week volume targets?
- [ ] Does the plan NEVER recommend sending cold from the primary domain?
- [ ] Are bounce thresholds clear (target <2%, warning 2-5%, critical >5%)?
- [ ] Are complaint thresholds clear (target <0.1%, critical >0.3%)?
- [ ] Is Google Postmaster Tools registration included?
- [ ] Is blacklist monitoring included with specific blacklists named?
- [ ] Does the incident response plan have time-based escalation steps?
- [ ] Is there a quarterly audit checklist?
- [ ] Are unsubscribe requirements specified (CAN-SPAM 10-business-day floor, GDPR, and RFC 8058 one-click headers honored within 48h for bulk mail)?
- [ ] Is email validation mentioned but NEVER described internally?

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
