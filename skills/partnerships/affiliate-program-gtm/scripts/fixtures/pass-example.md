# Affiliate Program GTM Blueprint: StackPulse B2B

**Owner:** Elena Rostova (Head of Partnerships)
**Date:** 2026-11-12
**Platform:** PartnerStack

## Program Scope & Distinction

- **Program Positioning:** B2B cash-commission affiliate program for DevOps newsletters, technical YouTubers, and implementation consultants.
- **Boundary vs. Referral & Partner Programs:** Strictly separated from customer `referral-programs` (in-app user credits) and `partner-programs` (agency co-sell margin and deal registration).
- **Target Publisher Archetypes:** B2B engineering newsletters, practitioner YouTube channels, fractional RevOps/DevOps consultants, and high-intent software comparison sites (excluding coupon aggregators).

## Commission Base, Payout Structure & CAC Payback Guardrails

- **Commission Base:** Net Cash Collected (`gross_collected - discounts - refunds`), reconciled after a 30-day refund hold. Never paid on gross ARR.
- **Gross Margin %:** 80%
- **Max CAC Payback Ceiling:** 6.0 months (and <=30% of 12-month gross profit).

| Tier | Qualification Criteria | Commission Rate / Bounty | Duration Cap | Implied Payback (Months) |
|---|---|---|---|---|
| Standard | 0-9 paid conversions/quarter | 20% of Net Cash Collected | 12 months max | 3.15 months |
| Premier | 10+ paid conversions/quarter | 25% of Net Cash Collected | 12 months max | 3.81 months |
| Mid-Market Bounty | Qualified ACV >= $10,000 | $600 flat CPA bounty | One-time post-30d | 1.50 months |

## Attribution, Cookie Window & Clawback Rules

- **Cookie Window:** 60 days, last non-direct affiliate click (organic/direct return visits preserve content affiliate attribution).
- **Payout Hold & Minimum:** 30-day settlement hold; $100 minimum payout threshold.
- **Clawback Policy:** Automatic negative-balance clawback for any refunds or chargebacks within 30 days.

## Fraud, Brand-Bidding & Compliance Controls

- **Brand-Keyword Bidding:** Strictly prohibited on Google and Bing Ads (`StackPulse`, `StackPulse pricing`); 24-hour takedown warning followed by commission forfeiture.
- **Coupon-Site & Extension Hijacking:** Coupon aggregators banned; browser-extension clicks stripped at checkout.
- **Self-Referral Prevention:** Automated matching on email domain, IP subnet, and Stripe card fingerprint voids self-referrals.
- **FTC 16 CFR Part 255 Disclosure:** Mandatory visible `"Affiliate / Paid Partner"` disclosure on every review, video, and newsletter placement.

## ICP Affiliate Recruitment & 30-Day Activation Sprint

| Sprint Window | Milestone | Enablement Asset | Target Metric |
|---|---|---|---|
| Days 1-7 | Outreach & Onboarding | Partner kit, swipe copy, tracking link | 25 ICP affiliates onboarded |
| Days 8-14 | First Content Ship | Sandbox account + benchmark dataset | 60% publish first placement |
| Days 15-30 | First Conversion Sprint | $150 first-conversion bonus + office hours | 30% drive first paid signup |

## Quality Check

- [x] Commission base reconciled to net cash collected after discounts and refunds
- [x] Duration cap and CAC payback ceiling explicitly modeled
- [x] Brand-bidding, coupon hijacking, self-referral, and FTC disclosure controls enforced
- [x] 30-day ICP affiliate recruitment and activation sprint defined
