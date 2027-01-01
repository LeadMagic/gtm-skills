# A/B Testing — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Sean Ellis's high-tempo experimentation system, GrowthHackers ICE / WiderFunnel PIE prioritization, Optimizely statistical testing, and Ron Kohavi's online controlled experiment standards.

## 1. Prioritization Rubrics: ICE vs. PIE

| Model | Dimensions (1–10 Scale) | Formula | Best-Fit Stage |
|---|---|---|---|
| **ICE (GrowthHackers)** | **I**mpact, **C**onfidence, **E**ase | `(I + C + E) / 3` | Early/mid-stage GTM teams optimizing test velocity |
| **PIE (WiderFunnel)** | **P**otential, **I**mportance, **E**ase | `(P + I + E) / 3` | Mature funnels where traffic allocation and strategic importance dominate |

**Velocity Rule (Sean Ellis):** Two well-scoped tests per week at `n >= 200` per variant beat one over-engineered test per quarter.

## 2. Sample Size, Power & Minimum Detectable Effect (MDE)

Never launch a test without pre-calculating required sample size (`alpha = 0.05`, `power = 0.80`):

| Baseline Conversion | Minimum Detectable Effect (Relative) | Target Variant Rate | Approx. Sample / Variant |
|---|---|---|---|
| `2.0%` (e.g., cold reply) | `+30%` relative | `2.6%` | `~9,200` sends |
| `2.0%` (e.g., cold reply) | `+50%` relative | `3.0%` | `~3,800` sends |
| `5.0%` (e.g., landing page) | `+25%` relative | `6.25%` | `~5,000` visits |
| `15.0%` (e.g., demo show rate) | `+20%` relative | `18.0%` | `~1,850` leads |

## 3. Ron Kohavi's Trustworthy Experiment Guardrails

- **No Peeking / Early Stopping:** Stopping a test the moment `p < 0.05` inflates false-positive rates above 25%. Commit to a fixed sample size or use sequential testing bounds.
- **Downstream Metric Hierarchy:** Never declare a winner on open rate or CTR if downstream reply-to-meeting or SQL conversion drops. Always pair a primary conversion metric with a **guardrail metric** (e.g., unsubscribe/spam rate `<= 0.3%`, bounce rate `<= 2%`).
- **Pre-Registration:** Log hypothesis, primary metric, MDE, and runtime before sending the first variant.
- **Segment Check:** Validate results across new vs. returning visitors (or cold vs. warm cohorts) to catch novelty effects.
