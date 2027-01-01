---
name: cancel-save-dunning
description: >-
  Use when building or fixing self-serve SaaS cancellation save flows and
  failed-payment dunning recovery. Produces a reason-coded exit survey,
  save-offer routing table, ethical no-dark-pattern guardrails, and a
  7/14/21-day dunning and smart-retry schedule.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: growth
  tags: [churn, cancel-flow, dunning, retention, involuntary-churn, pause-flow, billing]
  related_skills: [churn-prevention, churn-prediction, renewal-and-ndr-management, lifecycle-drips, pricing-strategy]
  frameworks:
    - "Patrick Campbell / ProfitWell Retain — Cancel-Flow & Save-Offer Benchmarks"
    - "Stripe Billing — Smart Retries & Involuntary Churn Recovery"
    - "Elena Verna — Self-Serve Retention & Pause Flows"
---

# Cancel-Save & Dunning Playbook

## Overview

In self-serve B2B and prosumer SaaS, 20–40% of monthly churn is involuntary (expired cards, insufficient funds, bank blocks) and another 15–25% of voluntary cancellations are recoverable when matched to the user's actual reason for leaving. Yet many teams either trap users in dark-pattern mazes—creating chargebacks and regulatory risk—or offer a flat 20% discount to everyone regardless of why they clicked Cancel.

This skill designs an ethical, high-recovery reactive cancellation and dunning system: a reason-coded cancel-flow exit survey, a dynamic save-offer routing table (price → time-boxed discount, seasonal → pause, over-provisioned → downgrade, missing feature → workaround/roadmap), explicit dark-pattern guardrails (FTC Click-to-Cancel / consumer protection alignment), and a 7/14/21-day failed-payment dunning and smart-retry schedule.

## When to Use

- Designing or refactoring an in-app self-serve cancellation modal and save-offer logic
- Reducing involuntary churn from failed renewals and expired credit cards
- Replacing blanket cancellation discounts with reason-matched pause, downgrade, or support offers
- Auditing cancel flows for compliance with consumer-protection and click-to-cancel standards

Do NOT use for:
- Proactive health scoring and CSM-led churn intervention weeks before renewal — use `churn-prevention` or `churn-prediction`
- Enterprise annual contract renewal playbooks — use `renewal-and-ndr-management`

## Authoritative Foundations

- **Patrick Campbell / ProfitWell Retain (Paddle Retain) — Cancel-Flow & Save-Offer Benchmarks.** Demonstrates that personalized salvage offers matched to cancellation reason outperform generic discounts, and that involuntary churn recovery (retries + pre-dunning + card-updater) is the highest-ROI retention lever.
- **Stripe Billing — Smart Retries & Involuntary Churn Recovery.** Uses network-level card-account-updater, ML-timed retry windows (aligning with payroll/bank clearing), and in-app payment banners alongside email dunning to recover 40–60% of failed payments.
- **Elena Verna — Self-Serve Retention & Pause Flows.** Advocates friction-free self-serve pause and plan-downgrade options for seasonal or budget-constrained users while banning deceptive "dark patterns" that erode long-term brand trust and trigger chargebacks.

## Step-by-Step Process

### Phase 1: Reason-Coded Exit Survey (Max 1 Screen)
Present 5–6 mutually exclusive, single-click cancellation reasons (plus optional free-text):
1. `Too expensive / budget cut`
2. `Seasonal / temporary pause in usage`
3. `Using too few seats / over-provisioned`
4. `Missing a required feature or integration`
5. `Switched to a competitor / built in-house`
6. `Technical bugs or onboarding friction`

### Phase 2: Dynamic Save-Offer Routing Table
Map each reason to **one** targeted offer with explicit eligibility rules (e.g., max 1 salvage discount per 12 months):
- *Too expensive* → Time-boxed discount (e.g., `25% off for 3 months`) or annual-switch credit.
- *Seasonal / temporary* → **Account Pause** (`1–3 months` at `$0` or minimal storage fee, preserving all data).
- *Over-provisioned* → **Instant Downgrade** to lower tier / fewer seats.
- *Missing feature / bugs* → **1:1 Solution Engineering / Support Escalation** + workaround guide.

### Phase 3: Ethical / No-Dark-Pattern Compliance Guardrails
> **Compliance Note:** This is an operational product design standard, not legal advice; confirm final UX with counsel.
- **Symmetric Cancellation Effort:** Cancel button must be reachable in <=2 clicks from Billing without phone calls or live-chat gates.
- **Clear Offer Terms:** Any save discount or pause must state the exact post-promo renewal price and auto-resume date upfront.
- **One Offer Limit:** Show at most 1 tailored save screen before an unambiguous, high-contrast `Confirm Cancellation` button.

### Phase 4: Failed-Payment Dunning & Smart-Retry Schedule (Day 0–21)
Combine silent infrastructure (Card Account Updater + Smart Retries) with a Day 0 / 3 / 7 / 14 / 21 multi-channel dunning sequence (in-app banner + email with 1-click hosted billing portal link, no login required) before soft-downgrade or suspension at Day 21.

## Output Format

Deliver a complete playbook matching `templates/output-template.md`:
1. Cancel-Flow Exit Survey & Reason Taxonomy
2. Dynamic Save-Offer Routing Table
3. Pause, Downgrade & Ethical Compliance Guardrails
4. Failed-Payment Dunning & Smart-Retry Schedule (Day 0–21)
5. Recovery KPIs & Experimentation Targets
6. Quality Check

## Quality Check

- [ ] Exit survey maps 5+ distinct cancellation reasons to targeted save offers (not blanket discounts)
- [ ] Pause and downgrade rules specify duration, data-retention, and eligibility caps
- [ ] Ethical / no-dark-pattern guardrails enforce <=2-click cancellation, clear renewal terms, and 1-offer cap
- [ ] Dunning schedule covers automated retries plus Day 0 through Day 21+ customer touchpoints

## Common Pitfalls

1. **Offering 30% off to every user who clicks Cancel.** Trains savvy customers to click Cancel every quarter for a perpetual discount. *Fix:* Gate discounts strictly to the `Price/Budget` reason with a 12-month cooldown.
2. **Hiding the final "Confirm Cancel" button or forcing a phone call.** Causes angry chargebacks, social backlash, and FTC Click-to-Cancel exposure. *Fix:* Keep a visible `Confirm Cancellation` button on the single save screen.
3. **Sending dunning emails that link to a login-walled settings page.** Users on mobile abandon when forced to reset forgotten passwords. *Fix:* Use tokenized 1-click hosted payment-update links.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of ProfitWell Retain benchmarks, Stripe Smart Retries, and Verna pause/ethical-cancel patterns
- `templates/output-template.md` — Cancel-save and dunning playbook template
- `scripts/check-output.py` — Executable validator enforcing exit-survey routing, pause/downgrade rules, dark-pattern guardrails, and 7/14/21-day dunning cadence

## Related Skills

- **churn-prevention**: Proactive health-score and CSM retention workflows
- **churn-prediction**: Predictive churn modeling before cancellation intent
- **renewal-and-ndr-management**: Contracted B2B renewal and expansion playbooks
- **lifecycle-drips**: Automated email orchestration supporting dunning and win-back
- **pricing-strategy**: Packaging and tiering that reduces price-driven churn
