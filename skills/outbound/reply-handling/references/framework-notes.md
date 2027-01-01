# Reply Handling — Framework Notes

Operational reference for `reply-handling` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **ColdIQ — Reply Classification Data** — Analysis of thousands of cold email
replies across campaigns. Their research identifies 8 recurring reply
categories and the optimal response windows for each. The data shows that
speed-to-lead for positive replies directly correlates with meeting booked
rate: replies within 15 minutes convert at 3x the rate of replies within
24 hours.
- **Force Management — Command of the Message®** — The Value Messaging
Framework provides structured responses to common objections. When a prospect
says "we already have a solution for this," the CoM framework maps that to
a Required Capabilities gap: "Most solutions handle [basic capability], but
struggle with [advanced capability] that [positive business outcome] requires."
Each objection category maps to a specific CoM element to address.
- **Winning by Design — SPICED** — The Situation → Pain → Impact → Critical
Event → Decision lifecycle determines which response is appropriate. A
"not right now" reply from a prospect in the Pain phase gets a different
response than the same reply from a prospect in the Decision phase. SPICED
lifecycle awareness prevents burning prospects with the wrong follow-up.
- **Huthwaite — SPIN** — The SPIN questioning sequence is embedded in the
human-handoff playbooks. When an SDR receives a positive reply and schedules
a call, the preparation includes a SPIN discovery framework tailored to
the specific signal that triggered the initial outreach.
- **Sandler — Pain Funnel** — When a prospect replies with an objection, the
Sandler Pain Funnel provides the response structure: acknowledge, deepen
the pain, isolate the objection, validate. Not all replies that look like
"not interested" are terminal — many are unarticulated pain points that
the Pain Funnel can surface.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Sending platform:** Smartlead, Instantly, Salesforge, Apollo, other?
- 2. **CRM:** Salesforce, HubSpot, Attio, Pipedrive, other? This determines
- 3. **SDR team structure:** Who handles replies? SDR first, then AE escalation?
- 4. **SLA targets:** What's the speed-to-lead target for positive replies?
- 5. **Meeting booking process:** How are meetings booked? Calendar link
- 6. **Current reply volume:** How many replies per day/week? This determines
- 7. **Common objection patterns:** What objections do you already know you
- **Phase 2: Research**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Auto-responding to everything.** Not every reply needs a response,
2. **Slow response to positive replies.** The #1 destroyer of cold email
3. **Arguing with "not interested."** When someone says they're not
4. **Treating all objections the same.** "Already have a solution" and
5. **Missing the referral opportunity in Category 5.** When someone says
6. **Not pausing on OOO properly.** If an out-of-office reply says
7. **No weekly audit.** Reply classification accuracy degrades over time
8. **Platform mismatch.** Smartlead's reply category system is powerful

## Artifact Quality Criteria

- [ ] Are all 8 categories defined with clear examples?
- [ ] Does each category have a defined routing (human or automated)?
- [ ] Are SLA targets specified for human-handled categories?
- [ ] Do auto-reply templates sound human (first name, matching tone, no
- [ ] Is Category 6 (not interested) honored immediately with no argument?
- [ ] Do objection responses use CoM framework elements, not product pitches?
- [ ] Is Category 7 (out of office) handled with proper pause/resume logic?
- [ ] Is Category 8 (spam/abuse/other) flagged for human review, not
- [ ] Are escalation rules clear with trigger conditions and time targets?
- [ ] Is there a weekly audit checklist for ongoing quality?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/reply-funnel-reference.md` | Domain reference material |
| Deep-dive reference | `references/reply-taxonomy.md` | Domain reference material |
