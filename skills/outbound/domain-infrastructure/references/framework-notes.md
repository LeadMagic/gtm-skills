# Domain Infrastructure — Framework Notes

Operational reference for `domain-infrastructure` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

| Authority / Model | Operational Rule | Quantitative Threshold / Trigger |
|---|---|---|
| **Eric Nowoslawski — Growth Engine X** | Cap blast radius per domain and maintain hot backup capacity | **2 inboxes/domain** (3 max); **30–40 sends/inbox/day**; **1:1 backup inboxes** + **50% spare warming** capacity at all times |
| **Google Workspace & Microsoft 365 Bulk Sender Guidelines** | Enforce domain-level authentication and strict new-tenant throttling | SPF + DKIM + DMARC alignment required; keep cold volume <=40/inbox/day (never near the 2,000/day Workspace transactional ceiling) |
| **ICANN / Domain Registration Best Practices** | Isolate secondary domains from the primary brand domain | Age domains >=14 days minimum (90+ days ideal) before cold sending; enable WHOIS privacy on 100% of sending domains |
| **Validity / Return Path — Sender Score** | Monitor domain-level reputation and rotate degraded domains immediately | Rotate any sending domain out of active campaigns if Sender Score drops <70 or bounce rate >2% |

## Phase Decision Gates & Thresholds

1. **Phase 1 — Intake Gate:** Capture all 9 inputs before selecting registrars or providers: primary corporate domain (strictly excluded from cold sending), target daily volume, monthly budget, existing secondary domains/age, preferred mailbox provider(s), registrar/DNS host, sending platform, warmup plan, and GDPR/data residency needs.
2. **Phase 2 — Domain & Provider Research:**
   - Verify primary domain health (Google Postmaster Tools, blacklist status, existing SPF/DKIM/DMARC) so brand reputation is clean.
   - Select secondary domain names using `[brand][variant].com` / `[brand]ops.com` patterns: **no hyphens**, **<=20 characters**, **standard TLDs (.com/.co/.io)**, **no exact primary match**.
   - Compare provider unit economics: Google Workspace (~$7.20/user/mo Business Starter), M365 (~$6.00/user/mo Business Basic), Zoho (~$1–$4/user/mo). Mix Google + M365 across domains for ESP diversity.
3. **Phase 3 — Capacity & Provisioning Execution:**
   - Run `scripts/outbound-capacity-calc.py --config assets/sender-capacity-config.json` to compute required active inboxes, backup inboxes, domains, and 4-week warmup ramp.
   - **Blast-radius rule:** `mailboxes_needed = ceil(daily_target_volume / 40)`; **2–3 mailboxes per domain max**, minimum **3–5 domains** for production redundancy.
   - **DNS per domain:** SPF TXT (`v=spf1 include:... -all`), provider DKIM selector (`google._domainkey`, `selector1`/`selector2`, or `zoho._domainkey`), DMARC (`v=DMARC1; p=none; ...`), and custom tracking CNAME (`track.[domain]`). Wait 48h for propagation and verify with `dig +short TXT`.
   - **Inbox rotation:** Assign each prospect to a single mailbox for the entire sequence (never rotate mid-thread); balance daily volume ±10% across mailboxes.
   - **Monitoring:** Register every domain in Google Postmaster Tools and weekly blacklist checks before sending the first campaign email.

## Common Pitfalls to Prevent

1. **Sending cold email from the primary corporate domain:** One spam spike breaks password resets, invoices, and executive email. Fix: 100% isolation on secondary domains.
2. **Over-packing mailboxes per domain (>3):** One flagged inbox tanks the entire domain's reputation. Fix: cap at 2–3 mailboxes/domain.
3. **Spam-signaling mailbox names or shared tracking domains:** Addresses like `cold1@` or default sequencer tracking links trigger filters. Fix: human names (`alex@`, `a.smith@`) + custom `track.` CNAME per domain.
4. **Sending from brand-new domains (<14 days) without warmup:** Immediate throttling or blacklisting. Fix: 2–4 week warmup ramp tracked in `assets/outbound-domain-tracker.csv`.

## Artifact Quality Criteria

- [ ] Primary corporate domain is explicitly excluded from all cold sending
- [ ] Domain & inbox math satisfies <=3 mailboxes/domain, 30–40 sends/inbox/day, and 1:1 / 50% backup capacity
- [ ] Copy-paste DNS records (SPF, DKIM, DMARC `p=none`, custom tracking CNAME) specified for every domain
- [ ] WHOIS privacy, 2FA/app passwords, and 48h DNS verification gate included
- [ ] Google Postmaster Tools and blacklist monitoring configured prior to campaign launch

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Model capacity & warmup | `scripts/outbound-capacity-calc.py` | Offline capacity & 4-week warmup ramp calculator (`--config`, `--json`) |
| Domain tracker asset | `assets/outbound-domain-tracker.csv` | Domain, DNS auth, inbox count, and warmup pool tracker |
| Capacity config asset | `assets/sender-capacity-config.json` | Sample capacity & conversion rate config |
| Deep-dive references | `references/eric-nowoslawski-outbound.md`, `references/deliverability-primer.md`, `references/provider-decision-matrix.md` | Scale math, deliverability fundamentals, and provider comparison |
