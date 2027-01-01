# Cancel-Save & Dunning Playbook: [Company / Product Name]

**Owner (DRI):** [Name, Role]
**Billing Stack:** [e.g., Stripe Billing + Custom Cancel Modal / Paddle Retain]
**Effective Date:** [YYYY-MM-DD]

## Cancel-Flow Exit Survey & Reason Taxonomy

- **Entry Trigger:** [Billing Settings → Cancel Plan (reachable in <=2 clicks)]
- **Survey Format:** [Single-click radio options + optional comment box]
- **Reason Codes:**
  1. `price_budget` — [Too expensive / budget constraints]
  2. `seasonal_pause` — [Temporary / seasonal pause in projects]
  3. `over_provisioned` — [Using fewer seats or features than plan includes]
  4. `missing_feature` — [Missing required integration or capability]
  5. `switched_competitor` — [Moving to alternative or in-house tool]
  6. `bugs_onboarding` — [Technical issues or setup friction]

## Dynamic Save-Offer Routing Table

| Exit Reason Code | Primary Save Offer | Offer Terms & Caps | Fallback if Declined |
|---|---|---|---|
| `price_budget` | [Time-boxed discount, e.g., 25% off for 3 months] | [Max 1 per 12 months; state post-promo price] | [Confirm cancellation] |
| `seasonal_pause` | [1–3 month Account Pause] | [$0/mo; data preserved; auto-resume notice 5d prior] | [Confirm cancellation] |
| `over_provisioned` | [Downgrade to Starter / reduce seats] | [Prorated credit or next-cycle switch] | [Confirm cancellation] |
| `missing_feature` | [Workaround guide + priority SE/PM review] | [Auto-create support ticket if selected] | [Confirm cancellation] |
| `switched_competitor` | [Optional feedback prompt (no discount)] | [Log competitor name for Win/Loss] | [Confirm cancellation] |

## Pause, Downgrade & Ethical Compliance Guardrails

> **Compliance Note:** Operational UX standard only—not legal advice; verify with counsel for FTC Click-to-Cancel and local consumer laws.

- **Max Clicks to Cancel:** [<= 2 clicks from Billing; zero phone/chat-gate required]
- **Max Save Screens:** [1 tailored offer screen max; high-contrast Confirm Cancellation always visible]
- **Pause & Downgrade Rules:** [Pause max 3 months; automatic email reminder 5 days before resume; instant downgrade available anytime]

## Failed-Payment Dunning & Smart-Retry Schedule

- **Silent Pre-Dunning & Retries:** [Card Account Updater enabled; Stripe Smart Retries across Day 1–21]
- **Customer Touchpoint Cadence:**

| Day | Channel | Trigger / Retry State | Message Focus & CTA | Account State |
|---|---|---|---|---|
| Day 0 | [In-App Banner + Email #1] | [Initial charge failed] | [Soft heads-up + 1-click tokenized card update] | [Active (Grace)] |
| Day 3 | [Email #2] | [Smart Retry #1 failed] | [Value reminder + 1-click card update] | [Active (Grace)] |
| Day 7 | [In-App Modal + Email #3] | [Smart Retry #2 failed] | [Urgent notice: service interruption risk] | [Active (Warning)] |
| Day 14 | [Email #4] | [Smart Retry #3 failed] | [Final warning before read-only mode] | [Soft-limited] |
| Day 21 | [Email #5] | [Final retry exhausted] | [Subscription canceled / paused to free tier] | [Downgraded / Canceled] |

## Recovery KPIs & Experimentation Targets

- **Voluntary Save Rate Target:** [e.g., 15%–22% retained via pause/downgrade/discount]
- **Involuntary Recovery Rate Target:** [e.g., >=55% failed payments recovered by Day 21]
- **Chargeback / Support Complaint Ceiling:** [< 0.2% of cancellations]

## Quality Check

- [ ] Exit survey routes 5+ distinct reasons to matched save offers (no blanket discounting)
- [ ] Pause and downgrade rules specify duration, data preservation, and eligibility limits
- [ ] Ethical no-dark-pattern guardrails enforce <=2-click cancellation and clear terms
- [ ] Dunning schedule covers silent retries plus Day 0, 3, 7, 14, and 21+ customer touchpoints
