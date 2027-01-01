# Google Ads Playbook — Framework Notes

Operational reference for `skills/demand-gen/google-ads-playbook/SKILL.md`. Grounded in Google Ads Help documentation (Performance Max Brand Exclusions, Quality Score Diagnostics, Offline Conversion Import) and B2B PPC unit-economics modeling.

## 1. Intent-Tiered Search Campaign Matrix

| Tier | Match Types | Bidding Strategy | Target IS Lost (Budget) | Primary KPI |
|---|---|---|---|---|
| Brand Defense | Exact, Phrase | Manual CPC or Target IS (90%+) | `< 5%` | Cost per Branded SQL, IS |
| High-Intent Category | Exact, Phrase | Max Conversions → tCPA (at `>= 30` SQLs/mo) | `< 15%` | Cost per SQL, SQL Rate |
| Competitor / Alternative | Exact, Phrase | Manual CPC / Max Clicks (capped) → tCPA | `15–30%` | Cost per SQL, Win Rate |
| Broad + Smart Bidding (Mature) | Broad (only with SQL OCI + negatives) | tCPA / Max Conversion Value | `< 20%` | Pipeline ROAS, CAC |

## 2. Quality Score Diagnostic & Remediation Matrix

Quality Score (`1–10`) is diagnostic, not a bidding lever. Fix the lowest-rated sub-component:

| Component | Symptom | Root Cause | Concrete Fix |
|---|---|---|---|
| Expected CTR (`Below Average`) | Low CTR (`< 2.5%` non-brand) | Generic headlines, broad match bleed | Put exact query in Headline 1–2; add numbers/timeframes; tighten to Exact/Phrase |
| Ad Relevance (`Below Average`) | Keyword-to-ad mismatch | Bloated ad groups (`> 15` keywords) | Split into tight thematic ad groups (`3–8` keywords); align RSA pins |
| Landing Page Experience (`Below Average`) | High bounce, slow LCP | Message mismatch or slow mobile page | Match H1 to ad headline; cut form fields to `<= 4`; target LCP `< 2.5s` |

## 3. Performance Max (PMax) Guardrails for B2B

1. **Brand Exclusions:** Create an account-level Brand List and apply it to every non-brand PMax campaign. Verify in Search Terms Insights weekly that branded queries are `0%` of PMax spend.
2. **Final URL Expansion:** Turn OFF initially. Only enable with strict URL-contains rules (`/solutions/`, `/use-cases/`) after core pages hit `>= 3%` LP CVR.
3. **Audience Signals:** Seed each Asset Group with Customer Match (closed-won + open pipeline) and Custom Segments built from high-intent search keywords and competitor URLs.
4. **Asset Completeness:** Supply `15` headlines (`<= 30` chars), `5` long headlines/descriptions, `4+` images (`1.91:1`, `1:1`), and `1+` native video (`15–30s`) to prevent Google auto-generated video slideshows.

## 4. `gclid` Offline Conversion Import (OCI) Specification

- **Click ID Persistence:** Capture `gclid` (and `gbraid`/`wbraid` for iOS) via hidden form fields on page load and persist to CRM Lead/Contact/Opportunity.
- **Upload Window:** Google Ads accepts `gclid` imports up to **90 days** post-click. Sync daily via CRM integration or scheduled warehouse export (`assets/offline-conversion-sync-gclid.sql`).
- **Conversion Hierarchy:**
  - `Lead_Form_Submit` → **Secondary** (diagnostic only once SQLs `>= 30/mo`)
  - `CRM_SQL_Qualified` → **Primary** (bidding optimization target)
  - `CRM_Closed_Won` → **Primary (Value-Based)** when `>= 15` deals/month, otherwise **Secondary** for ROAS reporting

## 5. PPC Unit-Economics Formulas (30.44-Day Month)

- `Daily Budget = Monthly Budget / 30.44`
- `Clicks = Monthly Budget / CPC`
- `Leads = Clicks * LP_CVR`
- `SQLs = Leads * SQL_Rate`
- `Won Deals = SQLs * Win_Rate`
- `Won ARR = Won Deals * ACV`
- `CAC = Monthly Budget / Won Deals`
- `ROAS = Won ARR / Monthly Budget`
- `Break-Even CPC = LP_CVR * SQL_Rate * Win_Rate * ACV`
- `Break-Even LP CVR = CPC / (SQL_Rate * Win_Rate * ACV)`

## 6. Write-Safety Guardrails Before Live Mutations

1. **Budget Cap Check:** Never raise daily budget `> 20%` in a single edit without resetting learning expectations; verify `daily_budget * 30.44 <= approved_monthly_budget`.
2. **Conversion Action Audit:** Confirm `Primary` conversion actions exclude raw `PageView` or unvalidated bot-prone form submits before switching to `tCPA`/`tROAS`.
3. **Negative List Attachment:** Verify shared negative keyword list + PMax Brand Exclusion list are attached before enabling any new campaign.
