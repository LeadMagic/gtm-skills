# Domain Infrastructure — Framework Notes

Operational reference for `domain-infrastructure` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Google Workspace Admin Best Practices** — Documentation on mailbox
provisioning, sending limits, and security configuration. Google Workspace
is the most common cold email mailbox provider due to deliverability
reputation and API access for sending platforms.
- **Microsoft 365 Exchange Online** — Admin documentation on mailbox
provisioning, outbound spam policies, and sending limits. M365 is second
most common. Higher reputation barrier for new tenants but stronger
deliverability once established.
- **Zoho Mail Admin** — Alternative provider for cost-conscious setups.
Lower per-mailbox cost but lower default sending limits and less API
maturity for sending platform integration.
- **ICANN / Domain Registration Best Practices** — Guidelines on domain
registration, WHOIS privacy, and domain age considerations. Domain age is
a reputation factor — newly registered domains (under 90 days) face higher
scrutiny from inbox providers.
- **Validity / Return Path — Sender Score** — Domain-level reputation scoring
that informs domain rotation decisions. A domain with a Sender Score below
70 should be rotated out of active sending.
- **Eric Nowoslawski — Growth Engine X.** Capacity planning for scale: **2
inboxes per domain** (contain blast radius), **1:1 backup inboxes** matching
active send capacity, **50% spare warming** at all times. Scale math: target
daily volume ÷ 30 sends/inbox ÷ 2 inboxes/domain = domains needed. Pair with
`email-deliverability` for warmup and monitoring. Playbook →
`references/eric-nowoslawski-outbound.md`.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Primary business domain:** What is the domain used for corporate email,
- 2. **Target sending volume:** How many total emails per day do you need to
- 3. **Budget:** What's the monthly budget for domains and mailboxes? This
- 4. **Current setup:** Any existing secondary domains or mailboxes already
- 5. **Preferred providers:** Any existing relationship with Google Workspace,
- 6. **Domain registrar:** Which registrar do you use? Do you use Cloudflare
- 7. **Sending platform:** Which platform will send the emails (Smartlead,
- **Phase 2: Research**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Sending from the primary domain.** This is the cardinal sin of domain
2. **Too few domains.** Running all mailboxes on a single domain means one
3. **Too many mailboxes per domain.** When one mailbox on a domain gets
4. **Spammy mailbox names.** `email-marketing@`, `sales-outreach@`, `cold1@`
5. **No WHOIS privacy.** Matching WHOIS registrant info across domains
6. **Sending from brand-new domains.** A domain registered yesterday and
7. **No tracking domain customization.** Using the sending platform's
8. **No monitoring before sending.** Setting up domains and mailboxes without

## Artifact Quality Criteria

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

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/deliverability-primer.md` | Domain reference material |
| Deep-dive reference | `references/eric-nowoslawski-outbound.md` | Domain reference material |
| Deep-dive reference | `references/output-artifacts.md` | Domain reference material |
| Deep-dive reference | `references/provider-decision-matrix.md` | Domain reference material |
