---
name: affiliate-program-gtm
description: >-
  Use when designing or auditing a B2B cash-commission affiliate program—setting
  net-cash commission bases, recurring vs flat-bounty unit economics, CAC-payback
  guardrails, cookie windows, ICP affiliate recruitment, and fraud/poaching controls.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: partnerships
  tags: [affiliate-program, commissions, cac-payback, fraud-controls, partnerstack]
  related_skills: [partner-programs, referral-programs, co-marketing, customer-marketing]
  frameworks:
    - "PartnerStack / SaaS Affiliate Benchmarks — Net Cash Collected & Recurring Commission Caps"
    - "Bessemer / OpenView — Gross-Margin-Adjusted CAC Payback Guardrails"
    - "FTC Endorsement Guides (16 CFR Part 255) — Material Connection Disclosure"
---

# Affiliate Program GTM

## Overview

A B2B cash-commission affiliate program pays creators, newsletters, consultants, and review publishers a cash bounty or recurring revenue share for net-new paying customers. Unlike customer `referral-programs` (one-off credits/gifts to existing users) or `partner-programs` (co-selling resellers, SIs, and technology alliances), affiliate programs operate on automated link/cookie attribution and strict unit-economics governance.

Without tight financial and fraud controls, affiliate programs quietly bleed margin—paying commissions on refunded invoices, gross ARR before discounts, brand-keyword search poaching, or coupon-extension hijacking. This skill builds a margin-safe B2B affiliate engine with net-cash commission reconciliation, CAC-payback caps, ICP publisher recruitment, activation sprints, and fraud enforcement.

## When to Use

- User asks to "launch an affiliate program", "design SaaS affiliate commission tiers", or "audit affiliate unit economics"
- User needs to model recurring rev-share vs. flat CPA bounty liability and CAC payback months
- User wants to stop brand-bidding, coupon-site leakage, or self-referral fraud
- User needs an ICP affiliate recruitment and 30-day activation sprint plan

Do NOT use for:
- Customer-to-customer referral credits or viral loops — use `referral-programs`
- Reseller, agency co-sell, or integration alliances — use `partner-programs`
- Joint webinars or co-authored campaigns without cash commissions — use `co-marketing`

## Authoritative Foundations

- **SaaS Affiliate Net-Cash Standard (PartnerStack / Impact Benchmarks).** Commissions are calculated strictly on **Net Cash Collected** (collected invoice revenue minus discounts, chargebacks, refunds, and taxes) after a 30-day refund/clawback hold—never on gross booked ARR.
- **Gross-Margin-Adjusted CAC Payback (Bessemer / OpenView).** Total affiliate CAC (commission + platform fees + bonus) divided by monthly gross margin must stay within target payback ceilings (typically `<= 6 months` for SMB/PLG and `<= 12 months` for mid-market).
- **FTC Endorsement Guides (16 CFR Part 255).** All affiliates must clearly disclose their material financial connection (`"Affiliate link"` / `"Paid partner"`) in content, newsletters, and reviews.

## Step-by-Step Process

### Phase 1: Commission Base & Unit Economics Design

1. Define **Commission Base = Net Cash Collected** (`gross_revenue - discounts - refunds`), with a **30-day payout hold** for chargeback/refund clawbacks.
2. Choose structure by ACV & churn profile:
   - **Recurring Rev-Share (15%–25% for 12 months):** Best for sticky SaaS (`NRR >= 105%`); always cap duration (12–24 months) rather than "lifetime" to protect terminal margin.
   - **Flat CPA Bounty (e.g., $200–$1,000 per qualified paid conversion):** Best for high-ACV or sales-assisted motions where ongoing rev-share erodes AE economics.
3. Run `scripts/affiliate-commission-calc.py` with `assets/affiliate-commission-policy.json` and `assets/affiliate-commission-tiers.csv` to verify CAC payback months and gross-margin ceilings.

### Phase 2: Attribution, Cookie Windows & Clawbacks

- **Cookie Window:** 30–60 days standard (90 days max for longer B2B evaluation cycles), using **last-non-direct-affiliate-click** so organic/direct visits do not overwrite a genuine affiliate touch, while coupon extensions cannot hijack checkout.
- **Minimum Payout & Clawback:** $100 minimum payout threshold; automatic negative-balance clawback on refunds within 30 days.

### Phase 3: Fraud, Brand-Bidding & Poaching Guardrails

Enforce four non-negotiable program terms (audited monthly via `assets/affiliate-fraud-audit.csv`):
1. **Zero Brand-Keyword Bidding:** Affiliates may not bid on branded terms (`[Brand]`, `[Brand] pricing`, `[Brand] coupon`) in Google/Bing Ads.
2. **No Coupon-Extension Hijacking:** Block browser-extension coupon injectors from overwriting checkout attribution.
3. **No Self-Referrals:** Block matching domains, payment cards, or IPs between affiliate and customer.
4. **FTC Disclosure:** Require visible affiliate disclosure on every review, video, or newsletter placement.

### Phase 4: ICP Affiliate Recruitment & 30-Day Activation Sprint

- Recruit **4 high-fit publisher archetypes**: niche B2B newsletters, workflow YouTubers/practitioners, implementation consultants, and high-intent comparison sites—not generic coupon aggregators.
- Run a **30-day activation sprint**: Day 1 welcome kit + tracking link -> Day 7 co-created swipe copy/teardown -> Day 14 first-conversion bonus -> Day 30 tier review.

## Output Format

Deliver a structured markdown blueprint matching `templates/output-template.md`:
1. Program Scope & Distinction (Affiliate vs. Referral vs. Partner)
2. Commission Base, Payout Structure & CAC Payback Guardrails
3. Attribution, Cookie Window & Clawback Rules
4. Fraud, Brand-Bidding & Compliance Controls
5. ICP Affiliate Recruitment & 30-Day Activation Sprint
6. Quality Check

## Quality Check

- [ ] Commission base explicitly defined as net cash collected (post-discounts & refunds) with clawback hold
- [ ] Recurring duration cap or flat bounty modeled with CAC payback months and gross-margin ceiling
- [ ] All 4 fraud controls (brand-bidding, coupon hijacking, self-referrals, FTC disclosure) enforced
- [ ] ICP publisher archetypes and 30-day activation sprint documented

## Common Pitfalls

1. **Offering "30% lifetime recurring" without modeling payback.** In Year 3, you pay 30% margin on renewals the affiliate had zero role in retaining. *Fix:* Cap recurring commissions at 12 months or step down after Year 1.
2. **Letting coupon sites claim 40% of organic checkouts.** Users searching `"[Brand] promo code"` at checkout were already buying. *Fix:* Exclude coupon aggregators and strip extension-injected cookies.
3. **Paying on gross ARR before refunds.** *Fix:* Reconcile payouts strictly against net cash collected after a 30-day hold.

## Execution Artifacts

- `references/framework-notes.md` — Net-cash commission math, payback thresholds, cookie rules, and fraud audit criteria
- `templates/output-template.md` — Complete B2B affiliate program blueprint template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `assets/affiliate-commission-tiers.csv` — Sample cohort revenue, discounts, refunds, and tier commission input
- `assets/affiliate-fraud-audit.csv` — Sample monthly affiliate fraud & compliance audit log
- `assets/affiliate-commission-policy.json` — Machine-readable commission cap and payback guardrail policy
- `scripts/affiliate-commission-calc.py` — Deterministic CLI calculator reconciling net cash base, recurring liability, and CAC payback
- `scripts/fixtures/fail-hollow-skeleton.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-fraud-controls.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-sections.md` — Supporting execution artifact
- `scripts/fixtures/fail-unguarded-payback.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **partner-programs**: Reseller, SI, and technology co-sell partner programs
- **referral-programs**: Customer-to-customer referral credits and viral loops
- **co-marketing**: Joint webinars and co-branded content without cash commissions
- **customer-marketing**: Turning power customers into advocates and case studies
