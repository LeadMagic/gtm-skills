# Email Deliverability — Framework Notes

Operational reference for `email-deliverability` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Google Postmaster Tools** — The authoritative source for Gmail deliverability
data. Provides domain-level spam rate, IP reputation, domain reputation,
feedback loop data, authentication status, and encryption status. Every
sending domain must be registered here. Google processes ~45% of B2B email
— if your Gmail deliverability is broken, your outbound is broken.
- **Microsoft SNDS (Smart Network Data Services)** — The equivalent for
Outlook/Hotmail/Office 365. Provides IP-level reputation data, spam
complaint rates, and trap hits. Microsoft processes ~20% of B2B email.
Combined with Google Postmaster Tools, these cover ~65% of all B2B inboxes.
- **M³AAWG (Messaging, Malware, Mobile Anti-Abuse Working Group)** — Industry
best practices for email sending. Their guidelines inform the volume limits,
authentication requirements, and complaint thresholds used by all major
inbox providers and email service providers.
- **Validity / Return Path** — Email certification and reputation data.
Industry-standard Sender Score (0-100) used by many inbox providers as a
reputation input. Sender Score above 90 is good; below 70 is concerning;
below 50 will cause widespread blocking.
- **RFC 7208 (SPF), RFC 6376 (DKIM), RFC 7489 (DMARC)** — The IETF standards
that define these protocols. This skill describes compliant configurations,
not every possible variation.
- **Eric Nowoslawski (Growth Engine X)** — Agency-scale deliverability defaults:
2 inboxes/domain, 30 sends/inbox/day baseline, 3-week warmup, 50% backup
capacity, 1:1 active-to-backup inbox ratio. → `references/eric-nowoslawski-outbound.md`
- **Eric Nowoslawski — Growth Engine X Cold Email Infrastructure.** Operational
defaults for agency-scale outbound: **2 inboxes per domain**, **30 sends/day/inbox**
baseline (escalate only on winning campaigns with ~1 positive per 50 sends),
**3-week warmup minimum**, **50% spare capacity** always warming, **1:1 backup
rule** (backup inboxes = active sending capacity for zero-downtime swap). Burned
inboxes are not reliably recyclable — provision fresh capacity. Canonical playbook →
`references/eric-nowoslawski-outbound.md`.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Sending domains:** List all domains being used for cold email. Confirm
- 2. **Mailbox details:** For each domain, how many mailboxes? Which provider
- 3. **Current volume:** How many emails per day per mailbox currently? If
- 4. **DNS access:** Who controls DNS? Do they have access to add SPF, DKIM,
- 5. **Current authentication status:** Are SPF, DKIM, DMARC already configured?
- 6. **Sending platform:** Which platform (Smartlead, Instantly, Salesforge,
- 7. **Deliverability issues:** Any known problems? Emails going to spam?
- **Phase 2: Research**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Sending cold email from the primary business domain.** One spam
2. **Skipping warmup.** A new domain sending 50 emails on Day 1 gets
3. **Soft DMARC (`p=none`) forever.** Many teams set `p=none` and never
4. **Ignoring bounce rate creep.** A bounce rate that creeps from 1% to 3%
5. **No email verification before sending.** Every unverified address in a
6. **Warmup-only via platform networks.** The automated warmup networks
7. **No DMARC reporting.** Without `rua` reports, you don't know who is
8. **Too many mailboxes per domain.** When one mailbox on a domain gets

## Artifact Quality Criteria

- [ ] Are SPF, DKIM, DMARC records provided in copy-paste format?
- [ ] Does SPF use `-all` (hard fail), not `~all`?
- [ ] Is DKIM using 2048-bit keys minimum?
- [ ] Does DMARC start with `p=none` and plan to progress to `p=reject`?
- [ ] Is the warmup schedule 2-4 weeks with per-week volume targets?
- [ ] Does the plan NEVER recommend sending cold from the primary domain?
- [ ] Are bounce thresholds clear (target <2%, warning 2-5%, critical >5%)?
- [ ] Are complaint thresholds clear (target <0.1%, critical >0.3%)?
- [ ] Is Google Postmaster Tools registration included?
- [ ] Is blacklist monitoring included with specific blacklists named?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/bounce-complaint-procedures.md` | Domain reference material |
| Deep-dive reference | `references/deliverability-primer.md` | Domain reference material |
| Deep-dive reference | `references/eric-nowoslawski-outbound.md` | Domain reference material |
| Deep-dive reference | `references/output-artifacts.md` | Domain reference material |
| Deep-dive reference | `references/sending-limits-reference.md` | Domain reference material |
