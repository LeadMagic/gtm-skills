---
name: incrementality-mmm
description: >-
  Use when designing causal marketing measurement beyond last-click attribution,
  including geo-holdout incrementality experiments and Media Mix Modeling (MMM).
  Produces a geo-holdout spec, MMM input data schema, saturation/marginal-ROI
  findings, and a capped budget reallocation table.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: analytics
  tags: [incrementality, mmm, media-mix-modeling, geo-holdout, causal-attribution, roas]
  related_skills: [attribution, growth-experimentation, campaign-analytics, brand-demand-allocation]
  frameworks:
    - "Meta Robyn & GeoLift — Open-Source MMM & Geo-Experimentation"
    - "Google Meridian — Bayesian Marketing Mix Modeling"
    - "Michael Kaminsky (Recast) — Incrementality-First Measurement"
    - "Eric Seufert (Mobile Dev Memo) — Incrementality & Ad Economics"
---

# Incrementality & Media Mix Modeling (MMM)

## Overview

Last-click and platform-reported ROAS systematically over-credit retargeting, branded search, and view-through conversions that would have happened organically. Cutting or scaling channels on platform ROAS alone burns budget on saturated channels while starving upper-funnel demand.

This skill establishes causal marketing measurement combining **geo-holdout incrementality experiments** (GeoLift style) with **Media Mix Modeling (MMM)** (Robyn / Google Meridian). It specifies the experiment design, weekly MMM data schema, diminishing-returns saturation findings, and a constrained budget reallocation table.

## When to Use

- User asks to "design a geo-holdout test", "spec an MMM dataset", or "measure true incremental lift"
- Platform-reported conversions exceed CRM closed-won or blended MER is worsening despite high ad-platform ROAS
- User needs to reallocate paid media budget across search, social, CTV, or sponsorships using marginal ROI
- User wants to calibrate multi-touch attribution with causal ground-truth experiments

Do NOT use for:
- Setting up multi-touch CRM/UTM attribution rules — use `attribution`
- Running on-site product or landing page A/B tests — use `a-b-testing` or `growth-experimentation`
- Reviewing weekly ad-platform pacing and creative CTR — use `campaign-analytics`

## Authoritative Foundations

- **Meta Robyn & GeoLift — Open-Source MMM & Geo-Experimentation.** Provides synthetic-control geo-lift power analysis (MDE, matched test/control markets) and ridge-regression MMM with geometric/Weibull adstock and Hill saturation curves.
- **Google Meridian — Bayesian Marketing Mix Modeling.** Incorporates Bayesian priors from geo-incrementality experiments directly into MMM estimation so observational models stay anchored to causal lift.
- **Michael Kaminsky (Recast) — Incrementality-First Measurement.** Separates average ROI from *marginal* ROI at current spend, warning against extrapolating MMM curves far outside historical spend ranges.
- **Eric Seufert (Mobile Dev Memo) — Incrementality & Ad Economics.** Defines incremental CAC (`iCAC = incremental spend / incremental conversions`) and explains why platform attribution collapses under privacy/cookie loss.

## Step-by-Step Process

### Phase 1: Design the Geo-Holdout Incrementality Experiment

1. Select the target channel (e.g., Paid Social prospecting or YouTube/CTV) where platform ROAS is disputed.
2. Match **Test vs. Control geo markets** (DMAs/states/regions) using pre-period correlation and synthetic control weighting.
3. Lock **Minimum Detectable Effect (MDE)** (typically 8%–15%), **Statistical Power** (>=80%), **Confidence** (90%–95%), and **Duration** (4–6 weeks run + 1–2 weeks cooldown).

### Phase 2: Specify the MMM Input Data Schema

Define a weekly (104–156 weeks preferred, minimum 52 weeks) dataset at national or geo-panel grain containing:
- **Target KPI:** Weekly incremental conversions, qualified pipeline, or net new revenue
- **Paid Media Variables:** Spend AND impressions/clicks per channel (Search, Social, Display, CTV, Events)
- **Control Variables:** Organic search demand, seasonality/holidays, pricing/promo flags, macro/competitor events

### Phase 3: Estimate Saturation & Marginal ROI

1. Fit adstock (carryover decay) and Hill saturation curves per channel.
2. Compare **Average ROAS/iCAC** vs. **Marginal ROAS/iCAC** at current weekly spend to identify saturated channels (flat curve) vs. under-funded channels (steep slope).

### Phase 4: Build a Capped Budget Reallocation Table

Reallocate spend from low marginal-ROI channels to high marginal-ROI channels, applying explicit **min/max spend caps** (e.g., +/-25% per quarter) so the model never recommends extreme extrapolations outside observed spend history.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Geo-Holdout Experiment Specification
2. MMM Input Schema Specification
3. Saturation & Marginal-ROI Findings
4. Budget Reallocation Table
5. Quality Check

## Quality Check

- [ ] Geo-holdout spec defines test/control market split, MDE, power, and test duration
- [ ] MMM input schema includes >=4 weekly fields covering target KPI, media spend, impressions, and controls
- [ ] Findings distinguish average ROI from marginal ROI and note saturation/adstock behavior
- [ ] Budget reallocation table includes >=3 channels with explicit min/max spend caps
- [ ] Extrapolation limits and post-reallocation validation tests are documented

## Common Pitfalls

1. **Optimizing on average ROI instead of marginal ROI.** A channel with high average ROI can already be 95% saturated on the next dollar. *Fix:* Reallocate strictly on marginal ROI at current spend.
2. **Running geo-holdouts that are underpowered.** Small DMAs or 1-week tests cannot detect a 10% lift. *Fix:* Run pre-test power analysis to lock MDE and duration before pausing spend.
3. **Removing spend caps in MMM optimizers.** Unconstrained optimizers suggest 10x increases in untested channels. *Fix:* Enforce +/-20–30% reallocation guardrails and validate with a follow-up holdout.

## Execution Artifacts

- `references/framework-notes.md` — Causal measurement notes for Meta Robyn/GeoLift, Google Meridian, Recast, and Mobile Dev Memo
- `templates/output-template.md` — Structured geo-holdout, MMM schema, and budget reallocation template
- `scripts/check-output.py` — Validator enforcing holdout power/duration, MMM schema rows, saturation analysis, and capped budget reallocation

## Related Skills

- **attribution**: CRM and UTM multi-touch attribution baseline
- **growth-experimentation**: Experiment prioritization and statistical rigor
- **campaign-analytics**: Weekly channel pacing and creative diagnostics
- **brand-demand-allocation**: Strategic split between brand demand and capture
