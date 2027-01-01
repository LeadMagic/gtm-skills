# Attribution — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Bizible (Marketo Measure), Full Circle Insights, Google Analytics 4 algorithmic attribution, and Dreamdata account-based B2B attribution.

## 1. Attribution Model Selection by GTM Motion

| Model | Credit Allocation Rule | Best-Fit GTM Motion | Primary Blind Spot |
|---|---|---|---|
| **First-Touch** | 100% to first recorded interaction | Top-of-funnel awareness / content audits | Ignores middle/bottom-funnel conversion drivers |
| **Last-Touch** | 100% to final touch before opp/close | High-velocity PLG or direct-response PPC | Over-credits branded search & retargeting |
| **U-Shaped (40/20/40)** | 40% First Touch, 40% Lead Creation, 20% middle | Inbound + SDR hybrid (`30–90` day cycle) | Underweights opportunity-stage sales/event touches |
| **W-Shaped (30/30/30/10)** | 30% FT, 30% LC, 30% Opp Creation, 10% middle | Mid-market / Enterprise (`90–180+` day cycle) | Requires strict CRM opportunity-contact role hygiene |
| **Account-Based (Dreamdata)** | Aggregates all buying-group touches per account | Enterprise buying committees (`4+` stakeholders) | Harder to isolate individual rep/ad ROI |

## 2. Lookback Windows & UTM Governance

- **Lookback Window Rule:** Set lookback window to `1.5x – 2.0x` your median sales cycle (e.g., `90` days for a `45`-day cycle; `180–365` days for Enterprise).
- **Mandatory UTM Taxonomy:** Enforce lowercase-only `utm_source`, `utm_medium`, `utm_campaign` (and optional `utm_content` / `utm_term`). Strip whitespace and ban spaces or mixed case (`LinkedIn` vs `linkedin`) via link-builder validation.
- **CRM Source-of-Truth Rule (Full Circle):** Marketing-only platforms miss outbound calls, SDR emails, and executive dinners. Always join marketing touches with CRM Opportunity Contact Roles (`>= 2` contacts attached per opp).

## 3. Dark-Social & Self-Reported Reconciliation

Digital clicks undercount podcasts, word-of-mouth, LinkedIn zero-click posts, and Reddit threads. Pair automated multi-touch reporting with a required `"How did you hear about us?"` form field and reconcile monthly in a **triangulated attribution view** (Software-Tracked vs. Self-Reported vs. Incrementality Lift).
