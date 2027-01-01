# LinkedIn Ads Playbook — Framework Notes

Operational reference for `skills/demand-gen/linkedin-ads-playbook/SKILL.md`. Grounded in LinkedIn Marketing Solutions documentation, LinkedIn CAPI specs, and The B2B Institute 95:5 research.

## 1. Audience Sizing & ABM Tier Thresholds

| Tier | Linked Skill | Target Audience Size | Minimum Match | Audience Expansion | LAN |
|---|---|---|---|---|---|
| 1:1 / 1:Few ABM | `abm-1-to-1`, `abm-1-to-few` | `1,000 – 15,000` members | `>= 300` matched members | OFF | OFF |
| 1:Many ABM | `abm-1-to-many` | `15,000 – 60,000` members | `>= 300` matched members | OFF | OFF |
| Cold ICP Demand | `paid-social-strategy` | `20,000 – 150,000` members | N/A (native attributes) | OFF | OFF |
| Warm Retargeting | `paid-social-strategy` | `1,500 – 25,000` members | `>= 300` matched members | OFF | OFF |

## 2. Current Format Matrix (Zero Legacy Text Ads)

| Format | Funnel Stage | Specs & Best Practice | Primary Objective |
|---|---|---|---|
| Thought Leader Ads (TLA) | Cold / ABM 95% | Sponsor founder/SME posts; conversational hook in first 2 lines | Engagement, Website Visits |
| Document Ads | Cold / Mid-Funnel | 5–10 slide PDF (`1:1` or `4:5`); optional Lead Gen Form gate on slide 3 | Lead Generation, Engagement |
| Single Image Ads | Mid / Bottom Funnel | `1200x627` or `1080x1080`; 1 proof point + clear CTA | Website Conversions, Lead Gen |
| Video Ads | Cold / Mid-Funnel | `15–30s` `1:1` or `4:5`; burned-in captions; hook in 3s | Video Views, Website Visits |
| Lead Gen Forms | Mid / Bottom Funnel | 3–4 fields max; work email + company pre-filled; CRM webhook sync | Lead Generation |

*Legacy Text Ads and Dynamic/Spotlight Ads are excluded due to sub-0.05% CTR and low buying-committee visibility.*

## 3. Penetration & Frequency Guardrails

- **Audience Penetration (`Reach / Target Audience Size`):**
  - Cold ICP: target `20% – 45%` over 30 days. `< 15%` indicates underfunded budget or over-narrowed bid cap.
  - ABM Lists: target `30% – 60%` over 30 days. `> 75%` signals list saturation; expand buying-committee functions or rotate offer.
- **30-Day Frequency Bands:**
  - Cold Demand Creation: `2.0 – 4.0x` (optimal memory without annoyance)
  - Warm / ABM Retargeting: `4.0 – 8.0x` (rotate creative every 21–28 days)
  - **Fatigue Trigger:** Frequency `> 8.0x` AND CTR decline `>= 25%` vs 14-day baseline → mandatory creative swap.

## 4. Insight Tag, CAPI & `li_fat_id` Conversion Spec

1. **Insight Tag:** Installed sitewide (consent-gated) for retargeting pools (30/90/180-day) and URL-rule conversions.
2. **Conversions API (CAPI):** Server-side POST to LinkedIn Conversions API with `eventId` deduplication and SHA-256 hashed email + `li_fat_id`.
3. **Offline CRM Sync (`li_fat_id`):** Persist `li_fat_id` at form submit (`assets/offline-conversion-sync-li.sql`) and upload `CRM_SQL_Qualified` + `CRM_Closed_Won` daily.

## 5. 35-Point Audit Scoring Weights

| Severity | Weight | Gate Behavior (`--strict`) |
|---|---|---|
| `critical` | `5` pts | Any `fail` triggers exit `1` |
| `high` | `3` pts | Flagged in remediation queue |
| `medium` | `2` pts | Tracked for sprint cleanup |
| `low` | `1` pt | Hygiene backlog |
