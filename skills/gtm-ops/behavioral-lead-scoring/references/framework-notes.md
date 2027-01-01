# Behavioral Lead Scoring — Framework & Mathematical Standards

## 1. Exponential Time-Decay Formula

Engagement signals lose predictive power rapidly. Rather than brittle 30-day "cliff" drops, use continuous exponential half-life decay:

```text
effective_points = base_points * (0.5 ** (days_elapsed / half_life_days))
```

| Event Category | Example Events | Base Points | Half-Life (Days) | Daily Cap |
| :--- | :--- | :--- | :--- | :--- |
| **Hand-Raiser** | `demo_request`, `contact_sales` | +60 | 14 | 1 |
| **High-Intent Commercial** | `pricing_page_view`, `roi_calculator_complete` | +25 to +30 | 14–21 | 1 |
| **Mid-Intent Evaluation** | `case_study_download`, `webinar_attended` | +15 | 21–30 | 2 |
| **Low-Intent Top-of-Funnel** | `blog_visit`, `newsletter_click` | +3 | 7 | 1 |
| **Noise (Filtered)** | `email_open` (MPP), `bot_click_lt_2s` | 0 | N/A | 0 |

## 2. Negative & Disqualifying Rules

| Rule Key | Condition | Score Impact | Routing Effect |
| :--- | :--- | :--- | :--- |
| `unsubscribe` | Global email opt-out | -100 | Block MQL; suppress outbound |
| `competitor_domain` | Domain in competitor list | -999 | Immediate `Disqualified` |
| `freemail_personal` | `gmail.com`, `yahoo.com`, `hotmail.com` | -30 | Block FastTrack |
| `careers_page_visit` | Visited `/careers` or `/jobs` | -15 | Prevent job-seeker inflation |

## 3. 2D Fit × Behavior Routing Matrix

Fit Tier (`A`, `B`, `C`, `D`) comes from `foundation/icp-scoring`. Behavior Score is the sum of decayed positive events minus negative penalties (floored at `0` unless disqualified).

| Fit Tier | Behavior >= 65 | Behavior 40–64 | Behavior < 40 | Disqualified Flag |
| :--- | :--- | :--- | :--- | :--- |
| **Tier A (Best Fit)** | `MQL-FastTrack` (5m SLA) | `MQL-Standard` (4h SLA) | `Nurture` | `Disqualified` |
| **Tier B (Good Fit)** | `MQL-FastTrack` (5m SLA) | `MQL-Standard` (4h SLA) | `Nurture` | `Disqualified` |
| **Tier C (Marginal)** | `Nurture` (SDR optional) | `Nurture` | `Nurture` | `Disqualified` |
| **Tier D (Out of ICP)** | `Disqualified` | `Disqualified` | `Disqualified` | `Disqualified` |

## 4. Backtesting & Nurture Recycle Governance

- **Backtesting Window**: Trailing 90 days of closed-won and Stage-2+ opportunities.
- **Target Precision**: `MQL-FastTrack` -> Stage-2 Opp >= 25%; `MQL-Standard` -> Stage-2 Opp >= 15%.
- **Recycle Rule**: If an MQL is not converted to SQL within 14 business days (or marked `Recycled` by SDR), apply a 50% behavioral score reset and return to automated Nurture for 30 days.
