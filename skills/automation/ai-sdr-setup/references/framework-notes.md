# Ai Sdr Setup — Framework Notes

Operational reference for `ai-sdr-setup` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### Anthropic — Tool Use and Human-in-the-Loop Patterns
AI agents should be given constrained tools, clear success criteria, and explicit approval gates for external actions. For SDR work, drafts can be automated, but sending, CRM mutation, and sequence enrollment need controls.
### ColdIQ — Signal-to-Action Routing
ColdIQ's automation patterns map observed signals to deterministic plays: hiring signal → hiring-specific sequence, funding signal → expansion or scale message, job change → champion-tracking play. AI SDRs work best when the routing is deterministic and the writing is assisted.
### Winning by Design — Bowtie Revenue Model
Outbound is only one stage of the revenue bowtie. AI SDRs should optimize for qualified pipeline and customer fit, not raw activity volume. The handoff to AE and CS must preserve context.
### 11x / Artisan / AiSDR / Jason AI — AI SDR Category Patterns
AI SDR platforms converge around the same operating model: data input, account/contact research, sequence generation, reply classification, and human handoff. Vendor choice matters less than workflow control.
### Justin Michael — Sales Borg (*Tech-Powered Sales*)
Michael's first book frames outbound automation as **semi-automation**, not full replacement: machines handle data, triggers, cadence execution, and A/B tests; humans handle empathy, referrals, strategic accounts, and all high-stakes replies. RevOps **orchestrates bots** — CRM, enrichment, and SEP must sync with suppression governance. AI SDR pilots should mirror this split: automate Tier 1–2 workflow steps, keep humans on send approval (week 1), positive replies, pricing, and legal threads. Part III caveat: bots can replace humans for commodity buying, not complex B2B value selling. Playbook → `cold-email-strategy/references/justin-michael-sales-borg.md`.

## Process & Threshold Guardrails

- **Phase 1: Scope the Pilot (Day 0)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Configure Data Inputs (Day 1-2)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Build Signal-to-Action Rules (Day 2-3)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Set Guardrails (Day 3-4)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Pilot and QA (Week 1-2)**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: Controlled Scale (Week 3-4)**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Starting with auto-send.** AI can produce plausible but wrong copy. Fix: draft-only pilot first.
2. **Mixed ICP pilot.** SMB, mid-market, and enterprise require different messages. Fix: one segment per pilot.
3. **No suppression logic.** Agents can accidentally contact customers, competitors, or opted-out contacts. Fix: suppression check before every sequence enrollment.
4. **Measuring only activity.** Emails sent is not success. Fix: track positive replies, meetings, bad-draft rate, and human override rate.
5. **No handoff map.** Agents keep replying when a human should intervene. Fix: hard handoff on positive intent, pricing, security, procurement, or legal.
6. **Unverified personalization.** AI invents reasons to reach out. Fix: require source URL or evidence for every personalized claim.

## Artifact Quality Criteria

- [ ] Pilot is limited to one ICP segment
- [ ] Human review gates are explicit
- [ ] Suppression and compliance rules are included
- [ ] Every trigger requires source evidence
- [ ] Handoff rules cover positive replies, objections, pricing, security, and legal topics
- [ ] Metrics include quality and safety, not just volume
- [ ] No autonomous send access is recommended before QA passes

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/justin-michael-sales-borg.md` | Domain reference material |
