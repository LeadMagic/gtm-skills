# Cancel-Save & Dunning — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented retention, billing, and PLG methodologies. Authors and vendors are cited for educational reference only and do not imply endorsement.

## 1. Patrick Campbell / ProfitWell Retain — Cancel-Flow & Salvage Benchmarks

**Core Premise:** Blanket discounts destroy margin without solving root causes. Matching the save offer to the exit reason maximizes net retained LTV:

| Exit Reason | Wrong Offer | High-Converting Salvage Offer |
|---|---|---|
| Too expensive | Generic product tour | Time-boxed discount (`25% off x 3 mo`) or lower tier |
| Seasonal / pause | Discount | `1–3 mo` Subscription Pause with data preserved |
| Over-provisioned | Pause | Instant seat/tier downgrade |
| Missing feature | Discount | Priority support / workaround + roadmap notification |

## 2. Stripe Billing — Smart Retries & Involuntary Churn Recovery

**Core Premise:** Up to 40% of SaaS churn is involuntary payment failure. Recovery requires silent backend automation before customer-facing dunning:
1. **Card Account Updater:** Automatically refreshes expired/reissued Visa/Mastercard/Amex numbers via card networks.
2. **ML Smart Retries:** Retries failed charges at optimal clearing windows (e.g., 1st/15th payroll cycles) up to 4–8 times over 21 days.
3. **Frictionless Payment Update:** Use hosted, tokenized billing-portal links in emails and persistent in-app banners so users update cards without logging in.

## 3. Elena Verna — Pause Flows & Ethical Guardrails

**Core Premise:** Pause flows convert hard churn into temporary dormancy for seasonal businesses. Crucially, ethical self-serve flows ban **dark patterns**:
- Never require calling support or chatting with a bot to cancel a self-serve online plan.
- Never bury `Confirm Cancellation` in low-contrast text or show >1 consecutive guilt-trip modal.
- Always disclose exact post-discount or post-pause billing dates.

## 4. Worked Hypothetical Example: $49/mo Prosumer SaaS

- **Monthly Voluntary Cancels:** 400 accounts (`$19.6k` MRR). Reason-routed save flow saves `18%` (`72 accounts`: 34 paused, 22 downgraded to `$19/mo`, 16 accepted `25% off x 3 mo` discount).
- **Monthly Failed Payments:** 220 accounts (`$10.8k` MRR). Smart Retries + Day 0/3/7/14/21 tokenized dunning recovers `58%` (`128 accounts`, `$6.3k` MRR saved/month).
