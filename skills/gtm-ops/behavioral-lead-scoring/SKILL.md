---
name: behavioral-lead-scoring
description: >-
  Use when designing or auditing a behavioral/engagement MQL scoring model
  that pairs with ICP fit scoring. Defines high- vs low-intent events, Apple MPP
  and bot-click filtering, exponential time-decay half-lives, negative rules,
  2D Fit x Behavior routing, and opp-conversion backtesting.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [lead-scoring, mql, behavioral-scoring, time-decay, routing, revops]
  related_skills: [icp-scoring, lead-to-account-routing, crm-lifecycle-architecture, gtm-metrics]
  frameworks:
    - "SiriusDecisions / Forrester — 2D Demand Spectrum (Fit x Engagement)"
    - "6sense / MadKudu — High-Intent vs Low-Intent Signal Decay"
    - "Jeff Ignacio — RevOps MQL Backtesting & Recycle Governance"
---

# Behavioral Lead Scoring

## Overview

Single-dimension lead scoring breaks in two ways: high-fit prospects who never show intent clog SDR queues, and low-fit students or bots who click five emails trigger false MQL alerts. Worse, Apple Mail Privacy Protection (MPP) pre-fetches email pixels and security scanners auto-click links, inflating raw engagement scores.

This skill builds a **2D Fit × Behavior** MQL scoring engine complementing `foundation/icp-scoring`: filtered event taxonomy, exponential time-decay half-lives, explicit negative/disqualifying rules, 2D routing thresholds, backtesting against Stage-2 opportunity conversion, and nurture recycle SLAs.

## When to Use

- User asks to build or fix an MQL scoring model in HubSpot, Marketo, Salesforce, or warehouse SQL
- SDRs complain that MQLs are "junk", "students", or "email-open false positives"
- User needs exponential time-decay math (`pts * 0.5^(days/half_life)`) and 2D Fit × Behavior routing

Do NOT use for:
- Account-level ICP firmographic/technographic fit scoring — use `foundation/icp-scoring`
- Territory, round-robin, and speed-to-lead routing mechanics — use `lead-routing-architecture`
- Product-qualified lead (PQL) usage thresholds — use `product-qualified-leads`

## Authoritative Foundations

- **SiriusDecisions / Forrester — 2D Demand Spectrum.** Separates **Fit** (who they are, from `icp-scoring`) from **Behavior** (what they do). Neither high fit alone nor clicks alone triggers an MQL.
- **6sense / MadKudu — Intent Decay & Bot Filtering.** Applies half-life decay so stale 90-day-old webinar attendance does not linger, and strips MPP proxy opens and security-scanner clicks (<2s post-delivery).
- **Jeff Ignacio — MQL Backtesting & Recycle Governance.** Calibrates MQL thresholds against historical Stage-2 opportunity conversion rather than arbitrary point guesses, and enforces 14-day/30-day nurture recycle loops.

## Step-by-Step Process

### Phase 1: Filter Noise (Apple MPP & Bot Clicks)

Exclude non-human signals before scoring:
1. **Email Opens**: Weight `0` points by default (Apple MPP pre-fetches >50% of opens). Never allow opens to increment MQL score.
2. **Security-Scanner Clicks**: Drop clicks occurring `< 2 seconds` after email delivery or hitting hidden honeypot links.

### Phase 2: Define Event Taxonomy, Decay Half-Lives & Negative Rules

Configure `assets/lead-scoring-rules.csv`:
- **High-Intent (Hand-Raiser / Commercial)**: `demo_request` (+60, half-life 14d), `pricing_page_view` (+25, half-life 14d), `roi_calculator_complete` (+30, half-life 21d).
- **Medium-Intent**: `case_study_download` (+15, half-life 21d), `webinar_attended` (+15, half-life 30d).
- **Low-Intent**: `blog_visit` (+3, half-life 7d, capped at 1/day).
- **Negative / Disqualifying**: `unsubscribe` (-100), `competitor_domain` (hard DQ), `freemail_personal` (-30), `careers_page_visit` (-15).

Apply exponential decay: `effective_pts = base_pts * (0.5 ** (days_since_event / half_life_days))`.

### Phase 3: Lock 2D Fit × Behavior Routing Matrix

Combine `Fit Tier` (`A`, `B`, `C`, `D` from `icp-scoring`) with `Behavior Score`:
- **MQL-FastTrack**: `Fit in (A, B)` AND `Behavior >= 65` -> SDR SLA 5 min.
- **MQL-Standard**: `Fit in (A, B)` AND `Behavior 40–64` -> SDR SLA 4 hours.
- **Nurture**: `Fit in (A, B)` with `Behavior < 40`, OR `Fit == C` with `Behavior >= 40`.
- **Disqualified**: `Fit == D` OR `Disqualifying negative rule triggered`.

### Phase 4: Backtest & Govern Recycle Rules

Validate thresholds against trailing 90-day closed-won/Stage-2 opp rates (target MQL-to-Opp >= 15%). Recycle unworked or unengaged MQLs back to Nurture after 14 days with a 50% score cooldown.

## Output Format

Deliver a structured markdown specification matching `templates/output-template.md`:
1. Noise Filtering Policy (MPP & Bot-Click Guardrails)
2. Behavioral Event Taxonomy & Half-Life Decay Table
3. Negative & Disqualifying Rules
4. 2D Fit × Behavior Routing Matrix
5. Backtest Calibration & Nurture Recycle Rules
6. Quality Check

## Quality Check

- [ ] Apple MPP email opens weighted `0` and security-scanner clicks filtered
- [ ] Every positive event has a `half_life_days` and exponential decay formula specified
- [ ] Negative/disqualifying rules cover unsubscribes, competitors, freemail, and job-seekers
- [ ] 2D Fit × Behavior matrix ensures neither fit alone nor clicks alone triggers MQL
- [ ] `scripts/lead-score-calculator.py` reconciles `input_leads == output_buckets`

## Common Pitfalls

1. **Scoring email opens as +5.** *Fix:* Set email opens to `0` due to Apple MPP pre-fetching.
2. **Allowing 20 blog visits to equal 1 demo request.** *Fix:* Cap low-intent events per day and apply 7-day half-life decay.
3. **1D point thresholds.** *Fix:* Require both Fit (`A/B`) AND Behavior (`>=40`) in the 2D matrix.

## Execution Artifacts

- `references/framework-notes.md` — 2D Demand Spectrum, decay math, and backtesting standards
- `templates/output-template.md` — Complete behavioral lead scoring specification template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `scripts/lead-score-calculator.py` — Offline half-life decay + 2D routing calculator (`--as-of`, `--json`)
- `assets/lead-scoring-rules.csv` — Event weights, half-lives, and negative rules
- `assets/routing-sla-matrix.csv` — 2D Fit × Behavior bucket & SLA routing table
- `assets/lead-score-policy.json` — Machine-readable decay & bot-filtering policy
- `assets/lead-events-sample.csv` — Sample lead event log for deterministic testing
- `scripts/fixtures/fail-incomplete-2d-matrix.md` — Supporting execution artifact
- `scripts/fixtures/fail-no-decay-formula.md` — Supporting execution artifact
- `scripts/fixtures/fail-no-mpp-filter.md` — Supporting execution artifact
- `scripts/fixtures/fail-no-negative-rules.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **icp-scoring**: Account-level Fit Tiering (`A/B/C/D`) that feeds the 2D matrix
- **lead-routing-architecture**: Territory and round-robin assignment once MQL triggers
- **funnel-conversion-diagnostics**: Measuring MQL-to-SQL conversion health
