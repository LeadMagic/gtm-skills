# Paid Advertising — Framework Notes

Operational reference for `skills/demand-gen/paid-advertising/SKILL.md`. Serves as the cross-platform allocator and governance hub routing execution to `google-ads-playbook`, `linkedin-ads-playbook`, and `meta-b2b-ads-playbook`.

## 1. Cross-Platform Allocation & Minimums Matrix

| Platform | Best Role | Min Viable Budget | Typical B2B CPC | Target Share (`$10K+` ACV) | Dedicated Playbook |
|---|---|---|---|---|---|
| **Google Ads** | High-intent Search + Brand-Excluded PMax | `$3,000/mo` | `$4–$15` | `30–45%` | `google-ads-playbook` |
| **LinkedIn Ads** | Buying-committee ABM, Thought Leader & Document Ads | `$3,000/mo` | `$7–$18` | `35–50%` | `linkedin-ads-playbook` |
| **Meta B2B Ads** | Retargeting + 1%–3% Lookalike prospecting | `$1,500/mo` | `$1.50–$6` | `15–25%` | `meta-b2b-ads-playbook` |
| **TikTok / Programmatic** | Incremental reach post-PMF | `$2,000/mo` | `$1–$4` | `0–15%` | `paid-social-strategy` |

*Note on LinkedIn formats:* Use Thought Leader Ads, Document Ads, Single Image, Video, and Lead Gen Forms. Do not allocate budget to legacy LinkedIn Text Ads.

## 2. Funnel-Stage Architecture Across Channels

1. **Top-of-Funnel (95% Out-of-Market Demand Creation):** LinkedIn Thought Leader Ads and Document Ads + Meta video/educational angles. Optimize for engagement, dwell time, and retargeting pool growth.
2. **Middle-of-Funnel (Retargeting & Proof):** Meta + LinkedIn 30/90-day retargeting pools with case studies, ROI calculators, and benchmark guides (`paid-social-strategy`).
3. **Bottom-of-Funnel (5% In-Market Capture):** Google High-Intent Search (Category + Competitor) + LinkedIn/Meta high-intent demo offers. Optimize on CRM SQL/Opportunity events.

## 3. Margin-Adjusted ROAS & Blended CAC Formulas

- **Channel Won ARR** `= (Spend / CPC) * LP_CVR * SQL_Rate * Win_Rate * ACV`
- **Channel Gross Profit** `= Channel Won ARR * Gross_Margin`
- **Blended CAC** `= Total Spend / Sum(Channel Won Deals)`
- **Break-Even Gross ROAS** `= 1 / Gross_Margin` (e.g., at `80%` gross margin, `1.25x` Gross ROAS = `1.0x` contribution break-even)
- **Margin-Adjusted ROAS** `= Sum(Channel Gross Profit) / Total Spend`

## 4. Cross-Platform Governance & Pitfalls to Prevent

1. **Running LinkedIn without Intent Capture:** LinkedIn creates demand that buyers later search on Google. Pair LinkedIn with Google Search brand + category defense.
2. **Optimizing on Platform CPL:** Platform-reported CPL ignores SQL qualification. Sync `gclid` (Google), `li_fat_id` (LinkedIn), and `event_id` CAPI (Meta) to CRM SQLs.
3. **Uncontrolled Retargeting Overlap:** Enforce `< 20%` audience overlap and exclude 180-day customers and 90-day open opportunities across all platforms.
4. **Creative Stagnation:** Rotate creative every `14–28` days (`ad-creative-strategy`) when frequency exceeds `3.5x` (Meta prospecting) or `8.0x` (LinkedIn).

## 5. Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Cross-platform hub workflow | `SKILL.md` | Channel mix, governance, and playbook routing |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable scenario table |
| Compute blended scenarios | `scripts/paid-media-roas-scenarios.py` | Blended CAC, break-even vs margin-adjusted ROAS |
| Validate deliverable | `scripts/check-output.py` | Tier-2 structure, math, and domain-rule validator |
