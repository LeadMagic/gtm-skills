# Affiliate Program GTM — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of B2B SaaS affiliate benchmarks, gross-margin-adjusted CAC payback guardrails, and FTC 16 CFR Part 255 disclosure standards.

## 1. Program Boundary: Affiliate vs. Referral vs. Partner

| Dimension | Affiliate Program (`affiliate-program-gtm`) | Customer Referral (`referral-programs`) | Partner / Reseller (`partner-programs`) |
|---|---|---|---|
| **Who Participates** | Creators, newsletters, publishers, consultants | Existing paying customers | Agencies, SIs, tech ISVs, resellers |
| **Incentive** | Cash rev-share or flat CPA bounty | Account credits, gift cards, swag | Co-sell margin, deal registration, MDF |
| **Attribution** | Automated tracking link + cookie window | Referral code / in-app invite | Deal registration + CRM partner tag |

## 2. Net-Cash Commission Base & Clawback Math

Never pay commissions on gross booked ARR. Always reconcile against **Net Cash Collected**:

\[
\text{Net Cash Base} = \text{Gross Collected} - \text{Discounts} - \text{Refunds} - \text{Chargebacks}
\]

- **Payout Hold:** Minimum **30 days** post-invoice settlement before commission becomes payable.
- **Clawback Rule:** Any refund or chargeback within the hold or billing period deducts from the affiliate's pending balance.

## 3. Commission Structure & CAC Payback Guardrails

| Structure | Typical B2B Benchmark | Duration / Cap | Best-Fit Motion |
|---|---|---|---|
| **Standard Recurring** | `15% – 20%` of Net Cash | `12 months` max | PLG / SMB SaaS (`ACV < $5K`) |
| **Tiered High-Volume** | `20% – 25%` of Net Cash | `12 months` max (`>=10` conversions/qtr) | Proven newsletter / YouTube partners |
| **Flat CPA Bounty** | `$250 – $1,000` per qualified conversion | One-time (after 30d active) | Mid-Market / Sales-Assisted (`ACV >= $10K`) |

### Payback & Margin Ceilings

\[
\text{Affiliate CAC Payback (months)} = \frac{\text{Total Commission + Platform Fee}}{\text{Monthly ARPA} \times \text{Gross Margin \%}}
\]

- **Healthy Payback Gate:** `<= 6.0 months` (SMB/PLG) or `<= 12.0 months` (Mid-Market).
- **Margin Ceiling:** Total affiliate payout + fees must not exceed `30%` of 12-month gross profit per acquired customer.

## 4. Fraud, Brand-Bidding & Poaching Controls

| Fraud Vector | Detection Signal | Enforcement Action |
|---|---|---|
| **Brand-Keyword Bidding** | Paid search ads on `[brand]`, `[brand] pricing`, `[brand] discount` | Immediate warning (24h takedown) -> commission forfeiture & ban |
| **Coupon-Extension Hijacking** | >50% conversions within 60s of checkout or zero top-of-funnel clicks | Strip attribution credit; ban coupon-aggregator domains |
| **Self-Referral** | Matching email domain, IP subnet, or Stripe card fingerprint | Void commission immediately |
| **Missing FTC Disclosure** | Affiliate link published without clear `"Paid partner / affiliate"` notice | Pause link payouts until compliant disclosure is added |

## 5. Cookie Window & Attribution Rules

- **Standard Window:** `30` to `60` days (extend to `90` days only for `ACV >= $15K`).
- **Attribution Model:** Last non-direct affiliate click (organic/direct return visits preserve the original content affiliate; checkout coupon sites are blocked from overwriting).
