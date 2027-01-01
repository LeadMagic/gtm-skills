# Meta B2B Ads Playbook — Framework Notes

Operational reference for `skills/demand-gen/meta-b2b-ads-playbook/SKILL.md`. Grounded in Meta Business Help (Conversions API, Event Deduplication, Advantage+ Campaigns) and B2B unit-economics governance.

## 1. ABO → CBO → Advantage+ Graduation Rules

| Stage | Budget Control | Audience Strategy | Graduation / Kill Gate |
|---|---|---|---|
| **Stage 1: ABO Validation** | Ad-Set Budget (`$50–$150/day`) | Isolated 1%–3% Lookalike, Interest Stack, or Broad | Graduate after `>= 15` qualified leads at `<= 1.2x` target CPL; kill if `> 2.0x` CPL at `1,500+` impressions |
| **Stage 2: CBO Consolidation** | Campaign Budget (`$2,000–$10,000/mo`) | 2–4 winning ad sets consolidated | Exit learning (`50` events/week) or shift to `CRM_SQL_Qualified` optimization |
| **Stage 3: Advantage+ Scaling** | Campaign Budget + Automated Placements | Broad + Customer Match + Lookalike signals | Scale budget `+20%` every 4–5 days while margin-adjusted ROAS `>= 3.0x` |

## 2. Pixel + CAPI Deduplication (`event_id`) & EMQ Spec

- **Deduplication Rule:** Both browser `fbq('track', ...)` and server-side CAPI POST must transmit identical `event_name` and `event_id` (e.g., UUID or `lead_id + timestamp`). Meta deduplicates within a 48-hour window.
- **Required Match Keys (EMQ >= 6.0):**
  - `em` (SHA-256 normalized email) — highest weight
  - `ph` (SHA-256 E.164 phone) — high weight
  - `fbp` (browser `_fbp` cookie) & `fbc` (`fbclid` parameter) — click/session attribution
  - `external_id` (CRM lead/user ID) — cross-device stitching

## 3. High-Intent Lead Form Qualification Rubric

- **Form Type:** Always select **Higher Intent** (adds slide-to-submit review screen).
- **Mandatory Qualifying Fields (`3–4` questions max):**
  1. Work Email (reject free-mail domains via CRM/conditional logic if enterprise-only)
  2. Company Headcount (`1–10`, `11–50`, `51–250`, `251+`) — disqualify `1–10` if below ICP floor
  3. Role / Seniority (`VP/Director`, `Manager`, `IC/Student`) — route `IC/Student` to nurture-only
  4. Primary Pain / Timeline (`Evaluating now`, `Next quarter`, `Just researching`)

## 4. Retargeting Overlap Suppression Rules

- **Cold Prospecting Exclusions:** Exclude 180-day Customers, 90-day SQLs/Open Opps, and 30-day Converters.
- **Audience Overlap Threshold:** Keep overlap between concurrent ad sets `< 20%` (check via Meta Audience Overlap tool) to prevent self-auction inflation.
- **Frequency Caps:** Cold `<= 3.5x` per 14 days; Warm Retargeting `<= 7.0x` per 14 days.

## 5. Margin-Adjusted ROAS & CAC Formulas

- `Impressions = (Monthly Spend / CPM) * 1000`
- `Clicks = Impressions * CTR`
- `Leads = Clicks * LP_CVR`
- `SQLs = Leads * SQL_Rate`
- `Won Deals = SQLs * Win_Rate`
- `Won ARR = Won Deals * ACV`
- `Gross Profit = Won ARR * Gross_Margin`
- `Gross ROAS = Won ARR / Monthly Spend`
- `Margin-Adjusted ROAS = Gross Profit / Monthly Spend`
- `CAC = Monthly Spend / Won Deals`
