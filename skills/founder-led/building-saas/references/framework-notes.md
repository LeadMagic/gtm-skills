# Building a SaaS — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of David Skok's SaaS Metrics, Jason Lemkin's SaaStr ARR Stages, and Winning by Design's GTM Index.

## 1. ARR Stage Milestones & Operating Focus

Trying to build Series B infrastructure at `$10K` MRR kills startup velocity. Match engineering, pricing, and GTM investments strictly to ARR stage:

| ARR Stage | Primary Objective | Product / Infra Rule | GTM & Hiring Gate |
|---|---|---|---|
| **$0 – $120K ARR (`$0–$10K` MRR)** | Validate willingness-to-pay with 10 design partners | Monolith + managed auth/billing (Stripe/Clerk); zero microservices | **Founder-led only**; 0 sales hires |
| **$120K – $1M ARR** | Prove repeatable ICP acquisition & `< 2%` monthly logo churn | Instrument core activation & retention events | Founder closes `10–20` deals -> hire `1–2` founding AEs |
| **$1M – $3M ARR** | Lock unit economics (`LTV:CAC >= 3x`, `Payback <= 12m`) | SOC2, role permissions, billing automation | First Sales Leader (`$1.5M–$2M` ARR floor; 70% fail if hired earlier) |
| **$3M – $10M ARR** | Scale multi-channel repeatability & NRR `>= 110%` | Dedicated RevOps, CS onboarding, API/integrations | Pod-based AE/SDR/CSM scaling gated by pipeline coverage |

## 2. Build vs. Buy Discipline

- **Always Buy (Commodity Infra):** Auth, billing/tax, transactional email, error tracking, analytics ingestion, enrichment APIs.
- **Always Build (Core Moat):** Proprietary workflow logic, domain-specific data models, and customer-facing UX differentiators.

## 3. Winning by Design GTM Index Pre-Scale Check

Before raising headcount burn above `$100K/mo`, score all 6 WbD GTM Index models (`1–10`). Any score `< 6` (especially **Math Model** or **Data Model**) must be fixed before hiring additional reps.

## Operational Audit & Execution Checklist (`building-saas`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to David Skok SaaS Metrics, SaaStr Stages, Winning by Design GTM Index rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (How do I build a SaaS company?; What tech stack should I use?; Start a SaaS from scratch) and hands off cleanly to `solo-founder-gtm, saas-metrics-calculator, pricing-strategy, sales-team-building` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
