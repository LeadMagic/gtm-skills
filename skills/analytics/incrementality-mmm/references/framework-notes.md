# Incrementality & Media Mix Modeling (MMM) — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented causal measurement methodologies. Framework and researcher names are cited solely for educational reference.

## 1. Meta Robyn & GeoLift — Open-Source MMM & Geo-Experimentation

**Core Premise:** Observational models (MMM) and experimental models (GeoLift) reinforce each other.

### GeoLift Design Parameters
| Parameter | Recommended Range | Purpose |
|---|---|---|
| **Test / Control Split** | 10%–25% of national revenue in holdout or treatment DMAs | Balances statistical power against revenue risk |
| **Power / Alpha** | >=80% power, alpha <= 0.10 (90% confidence) | Prevents false negatives on noisy geo data |
| **MDE** | 8%–15% relative lift | Realistic detectable effect for mid-funnel channels |
| **Duration** | 4–6 weeks active + 1–2 weeks post-period | Captures lagged B2B/consideration conversions |

### Robyn Adstock & Saturation
- **Adstock (Carryover):** Models how an impression today continues driving conversions over subsequent weeks (geometric decay or Weibull PDF).
- **Hill Saturation:** Models diminishing marginal returns so each additional dollar produces smaller incremental lift as spend rises.

## 2. Google Meridian — Bayesian Marketing Mix Modeling

**Core Premise:** Purely observational MMM struggles with collinearity (channels scaling together in Q4). Meridian solves this by injecting **geo-experiment lift results as Bayesian priors** into the MMM, anchoring channel coefficients to causal truth.

## 3. Michael Kaminsky (Recast) — Incrementality-First Measurement

**Core Premise:** Budget decisions depend on **marginal ROI** (the return on the *next* $1,000), not historical average ROI.

- Never extrapolate MMM predictions beyond **+/-25% to 30%** of observed historical spend range without running a fresh incrementality test.
- Always include **non-media control variables** (seasonality, brand search index, pricing changes, sales promos) to avoid attributing organic demand spikes to paid media.

## 4. Eric Seufert (Mobile Dev Memo) — Incrementality & Ad Economics

**Core Premise:** Platform-reported CPA/ROAS is a blended, self-attributed metric. Decision-makers must track **Incremental CAC (`iCAC`)**:
- `iCAC = Incremental Media Spend / Incremental Conversions (from Holdout)`
- Compare `iCAC` against LTV/Gross Margin payback windows rather than trusting in-platform conversion counts.

## 5. Worked Hypothetical Example

Suppose **CloudLedger** (`example.com`) spends $120k/month across Paid Search ($50k), LinkedIn Paid Social ($45k), and YouTube ($25k):
- **Geo-Holdout (LinkedIn, 12 matched DMAs, 5 weeks, 80% power, 10% MDE):** Shows true `iCAC` of $420 vs. platform-reported CPA of $190.
- **MMM Saturation Curve:** Paid Search is at 92% saturation (marginal ROAS 0.8x), while YouTube is at 38% saturation (marginal ROAS 2.4x).
- **Reallocation (with +/-25% caps):** Trim Paid Search from $50k to $38k (-24%), hold LinkedIn at $45k, and raise YouTube from $25k to $31k (+24%), reserving $6k for a follow-up YouTube geo-lift validation.
