# Behavioral Lead Scoring Specification: North America Mid-Market — 2026-12-30

## Noise Filtering Policy

- **Apple MPP Email Opens:** Weighted 0 points — excluded from MQL qualification to eliminate proxy-open inflation.
- **Bot / Security-Scanner Clicks:** Clicks occurring < 2 seconds post-delivery or hitting hidden honeypot links are dropped prior to scoring.

## Behavioral Event Taxonomy & Half-Life Decay

| Event Key | Intent Tier | Base Points | Half-Life (Days) | Daily Cap | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `demo_request` | High | 60 | 14 | 1 | Hand-raiser form submission |
| `pricing_page_view` | High | 25 | 14 | 1 | Known cookie or authenticated session |
| `case_study_download` | Medium | 15 | 21 | 2 | Mid-funnel evaluation |
| `blog_visit` | Low | 3 | 7 | 1 | Decays rapidly; capped 1/day |
| `email_open` | Filtered | 0 | 0 | 0 | Apple MPP noise |

**Decay Formula:** `effective_pts = base_pts * 0.5^(days_elapsed / half_life_days)`

## Negative & Disqualifying Rules

| Rule Key | Condition | Score Delta | Override / Routing Effect |
| :--- | :--- | :--- | :--- |
| `unsubscribe` | Global email opt-out | -100 | Suppress MQL & outbound |
| `competitor_domain` | Competitor domain match | -999 | Force Disqualified |
| `freemail_personal` | Personal email domain | -30 | Prevent FastTrack |
| `careers_page_visit` | Careers/jobs URL visit | -15 | Prevent job-seeker inflation |

## 2D Fit x Behavior Routing Matrix

| Fit Tier | Behavior >= 65 | Behavior 40-64 | Behavior < 40 |
| :--- | :--- | :--- | :--- |
| **Tier A** | `MQL-FastTrack` (5 min SLA) | `MQL-Standard` (4 hr SLA) | `Nurture` |
| **Tier B** | `MQL-FastTrack` (5 min SLA) | `MQL-Standard` (4 hr SLA) | `Nurture` |
| **Tier C** | `Nurture` | `Nurture` | `Nurture` |
| **Tier D** | `Disqualified` | `Disqualified` | `Disqualified` |

## Backtest Calibration & Nurture Recycle Rules

- **Backtest Sample:** Trailing 90 days, 1,420 scored leads, 268 Stage-2 Opportunities.
- **Observed Conversion:** MQL-FastTrack 29.4% -> Stage-2 Opp; MQL-Standard 17.8% -> Stage-2 Opp.
- **Nurture Recycle Rule:** Unconverted MQLs recycle after 14 business days with a 50% score cooldown for 30 days.
