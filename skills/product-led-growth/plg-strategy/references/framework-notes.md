# Product-Led Growth Strategy — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of OpenView (Blake Bartlett, Kyle Poyar), Wes Bush (*Product-Led Growth*), Elena Verna's PLG Growth Loops, and Guillermo Rauch's Vercel developer GTM.

## 1. Freemium vs. Free Trial vs. Reverse Trial (Wes Bush / Elena Verna)

Choosing the wrong entry model stalls either top-of-funnel volume or paid conversion:

| Model | Best-Fit Product | Conversion Benchmark (Visitor -> Paid) | Primary Risk |
|---|---|---|---|
| **Freemium** | High-virality / collaboration / bottom-up tools | `2% – 5%` (high signup volume, lower % paid) | Free users consume support/compute without upgrading |
| **Time-Boxed Free Trial (14d)** | Clear single-player ROI achievable in `< 7` days | `8% – 15%` (opt-in) / `30%–45%` (opt-out CC) | Users churn before reaching Aha! Moment if setup is heavy |
| **Reverse Trial (Elena Verna)** | Paid features unlocked for 14d -> auto-downgrade to Free | `10% – 18%` (combines trial urgency + freemium retention) | Requires crisp paywall-downgrade UX |

## 2. Product-Qualified Lead (PQL) Scoring & Hybrid Sales

Never route raw signups (`email verified`) to AEs. Trigger **Product-Led Sales (PLS)** only when **ICP Fit + Product Usage Intent** converge:
- **PQL Threshold Example:** `Company >= 50 employees (ICP)` **AND** `(>= 3 active seats invited OR >= 80% of free usage quota consumed OR pricing/SSO page visited)`.
- **Time-to-Value (TTV) Ceiling:** Target `< 15 minutes` from signup to first core value event; every extra manual setup step cuts Day-7 retention by `20%+`.

## 3. PLG Growth Loops (K-Factor & Expansion)

Build **endogenous loops** (shared workspaces, public embeds, `"Powered by"` watermarks, team invites) so every activated user naturally exposes `>= 1.5` peers to the product.

## Operational Audit & Execution Checklist (`plg-strategy`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to OpenView PLG Framework, Wes Bush Product-Led Growth, Kyle Poyar Growth Unhinged, Elena Verna PLG Growth Loops, Blake Bartlett PLG Traits, Guillermo Rauch Vercel Developer GTM, rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (Build a PLG motion; Should we go freemium or free trial?; Set up PQL scoring) and hands off cleanly to `developer-gtm, freemium-optimization, pricing-strategy, saas-metrics-calculator,` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
