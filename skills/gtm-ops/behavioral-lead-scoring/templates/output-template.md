# Behavioral Lead Scoring Specification: [Workspace / Segment] — [YYYY-MM-DD]

## Noise Filtering Policy

- **Apple MPP Email Opens:** Weighted **[0 points]** — excluded from MQL qualification.
- **Bot / Security-Scanner Clicks:** Clicks occurring **< [2] seconds** post-delivery or hitting hidden honeypot links are dropped prior to scoring.

## Behavioral Event Taxonomy & Half-Life Decay

| Event Key | Intent Tier | Base Points | Half-Life (Days) | Daily Cap | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `demo_request` | High | [60] | [14] | [1] | [Hand-raiser form submission] |
| `pricing_page_view` | High | [25] | [14] | [1] | [Authenticated or known cookie] |
| `case_study_download` | Medium | [15] | [21] | [2] | [Mid-funnel evaluation] |
| `blog_visit` | Low | [3] | [7] | [1] | [Decays rapidly; capped daily] |
| `email_open` | Filtered | [0] | [0] | [0] | [Apple MPP noise] |

**Decay Formula:** `effective_pts = base_pts * 0.5^(days_elapsed / half_life_days)`

## Negative & Disqualifying Rules

| Rule Key | Condition | Score Delta | Override / Routing Effect |
| :--- | :--- | :--- | :--- |
| `unsubscribe` | [Email opt-out] | [-100] | [Suppress MQL & outbound] |
| `competitor_domain` | [Competitor domain match] | [-999] | [Force Disqualified] |
| `freemail_personal` | [Personal email domain] | [-30] | [Prevent FastTrack] |
| `careers_page_visit` | [Careers/jobs URL visit] | [-15] | [Prevent job-seeker false positive] |

## 2D Fit x Behavior Routing Matrix

| Fit Tier | Behavior >= [65] | Behavior [40]-[64] | Behavior < [40] |
| :--- | :--- | :--- | :--- |
| **Tier A** | `MQL-FastTrack` ([5 min SLA]) | `MQL-Standard` ([4 hr SLA]) | `Nurture` |
| **Tier B** | `MQL-FastTrack` ([5 min SLA]) | `MQL-Standard` ([4 hr SLA]) | `Nurture` |
| **Tier C** | `Nurture` | `Nurture` | `Nurture` |
| **Tier D** | `Disqualified` | `Disqualified` | `Disqualified` |

## Backtest Calibration & Nurture Recycle Rules

- **Backtest Sample:** [Trailing 90 days, N leads, M Stage-2 Opps]
- **Observed Conversion:** [MQL-FastTrack X% -> Opp; MQL-Standard Y% -> Opp]
- **Nurture Recycle Rule:** [Unconverted MQLs recycle after 14 business days with 50% score cooldown]
