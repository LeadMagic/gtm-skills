# Behavioral Lead Scoring Specification: North America Mid-Market — 2026-12-30

## Noise Filtering Policy

- **Apple MPP Email Opens:** Weighted 0 points.
- **Bot Clicks:** Clicks < 2s post-delivery are dropped.

## Behavioral Event Taxonomy & Half-Life Decay

| Event Key | Intent Tier | Base Points | Half-Life (Days) | Daily Cap | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `demo_request` | High | 60 | None | 1 | Static lifetime points |

## Negative & Disqualifying Rules

| Rule Key | Condition | Score Delta | Override / Routing Effect |
| :--- | :--- | :--- | :--- |
| `unsubscribe` | Opt-out | -100 | Suppress |

## 2D Fit x Behavior Routing Matrix

| Fit Tier | Behavior >= 65 | Behavior 40-64 | Behavior < 40 |
| :--- | :--- | :--- | :--- |
| **Tier A** | `MQL-FastTrack` | `MQL-Standard` | `Nurture` |
| **Tier D** | `Disqualified` | `Disqualified` | `Disqualified` |

## Backtest Calibration & Nurture Recycle Rules

- Backtest Sample: Trailing 90 days, 1,420 leads, 268 Stage-2 Opps.
- Nurture Recycle Rule: 14 business days.
