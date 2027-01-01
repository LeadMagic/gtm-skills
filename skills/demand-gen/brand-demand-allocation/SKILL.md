---
name: brand-demand-allocation
description: >-
  Allocate B2B SaaS marketing budget between brand building and demand
  activation using the 95-5 Rule, Binet & Field horizon splits, Category Entry
  Points (CEPs), and distinctive brand assets. Use when setting annual or
  quarterly marketing budgets, defending brand spend, or fixing last-click
  attribution bias.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: demand-gen
  tags: [brand, demand-gen, budget-allocation, 95-5-rule, category-entry-points, attribution]
  related_skills: [marketing-strategy, paid-advertising, paid-social-strategy, attribution, gtm-metrics]
  frameworks:
    - "Byron Sharp — How Brands Grow (Mental & Physical Availability, Light Buyers)"
    - "Les Binet & Peter Field — The Long and the Short of It (Brand vs. Activation Balance)"
    - "Jon Lombardo & Peter Weinberg (LinkedIn B2B Institute) — The 95-5 Rule"
    - "Jenni Romaniuk — Building Distinctive Brand Assets & Category Entry Points"
---

# Brand & Demand Allocation

## Overview

B2B SaaS teams systematically over-invest in short-term lead capture (paid search, gated PDFs, bottom-of-funnel retargeting) because last-click attribution rewards channels that harvest existing demand. When 95% of category buyers are out-of-market today, starving brand building causes paid CAC to inflate as you exhaust the 5% in-market pool.

This skill builds a defensible brand-vs-demand budget allocation model, a 10+ Category Entry Point (CEP) inventory, a distinctive brand asset brief, and a non-last-click measurement scorecard grounded in empirical marketing science.

## When to Use

- User asks "how should we split brand vs. demand gen budget?"
- User is planning annual or quarterly marketing spend and needs a CFO-ready rationale
- Paid search / bottom-funnel CAC is rising while branded search volume is flat
- User wants to map Category Entry Points (CEPs) or justify non-last-click metrics

Do NOT use for:
- Tactical ad creative or bid settings inside a single ad platform — use `paid-advertising` or `paid-social-strategy`
- Multi-touch CRM attribution implementation — use `attribution`

## Authoritative Foundations

- **Byron Sharp — *How Brands Grow* (Mental & Physical Availability, Double Jeopardy).** Growth comes primarily from increasing mental availability (being thought of in buying situations) and physical availability (being easy to buy) among light and non-buyers, rather than hyper-targeting only heavy buyers.
- **Les Binet & Peter Field — *The Long and the Short of It*.** Demonstrates that over-indexing on short-term sales activation erodes long-term base demand; B2B requires balancing long-horizon brand memory building with short-horizon demand capture, evaluated over multi-quarter horizons.
- **Jon Lombardo & Peter Weinberg (LinkedIn B2B Institute) — The 95-5 Rule.** Roughly 95% of B2B buyers are out-of-market at any given moment; advertising works primarily by building future memory links so your brand is recalled when the buyer enters the 5% in-market window.
- **Jenni Romaniuk — *Building Distinctive Brand Assets* & Category Entry Points (CEPs).** Defines CEPs as the internal/external cues that trigger category buying, and distinctive assets (colors, shapes, sonic/verbal hooks) as the non-brand-name cues that link ads back to your brand.

## Prerequisites

- **Current marketing budget & channel mix:** Total quarterly/annual non-headcount program spend.
- **Sales cycle & ACV:** Typical buying cycle length (days/months) and target ACV.
- **Category & ICP context:** Target buying committee roles and primary buying triggers.

## Step-by-Step Process

### Phase 1: Growth-Stage & 95-5 Buyer-Market Diagnostic

1. Estimate your category's **in-market vs. out-of-market ratio** using average contract renewal cycles (e.g., 3-year software replacement cycle = ~8% per quarter, ~92% out-of-market).
2. Audit current spend split: classify every active line item as **Brand / Mental Availability** (un-gated reach, category education, founder/expert video, podcasts, PR, events) or **Demand Activation / Capture** (branded/high-intent search, review sites, retargeting, demo conversion).
3. Diagnose the failure mode:
   - *Capture-starved:* Brand > 65% with broken demo flow or missing high-intent search coverage.
   - *Memory-starved (most common):* Activation > 80%, flat branded search, rising CPCs, and heavy reliance on discounting.

### Phase 2: Brand vs. Activation Budget Split & Horizon Model

Set the split by company stage and sales-cycle lag, and lock an explicit **review horizon** (minimum 2–4 quarters for brand effects, monthly for activation):

| Company Stage | Brand / Mental Availability | Demand Activation / Capture | Brand Review Horizon |
|---|---|---|---|
| Early / Pre-PMF (<$2M ARR) | 20–30% | 70–80% (founder-led + high-intent) | 2 quarters |
| Growth ($2M–$20M ARR) | 40–50% | 50–60% | 3–4 quarters |
| Scale ($20M+ ARR) | 50–60% | 40–50% | 4–6 quarters |

Include explicit dollar/percentage allocations per channel and a **lag-adjusted expectation curve** so leadership does not kill brand programs in Month 2.

### Phase 3: Category Entry Point (CEP) Inventory (>=10 CEPs)

Build at least **10 distinct CEPs** using Romaniuk's *When / Where / Why / With Whom* structure, mapping each CEP to an ICP buying trigger, emotional/functional need, and memory hook:
- Example triggers: *board asks for AI efficiency*, *missed pipeline target*, *head of sales quits*, *SOC 2 audit deadline*, *legacy vendor price hike*.

### Phase 4: Distinctive Brand Asset Brief

Specify 3–5 non-name distinctive assets (visual palette/layout, recurring verbal phrase/framework, mascot/diagram style, founder/spokesperson format) and score each on **Fame** (how many buyers recognize it) and **Uniqueness** (how rarely competitors use it).

### Phase 5: Non-Last-Click Measurement Scorecard

Pair activation metrics with mental-availability leading indicators:
- **Share of Search (SoS):** Branded search volume / (Branded + Top 4 Competitors' branded search).
- **Direct & Organic Branded Traffic:** Non-paid visits to homepage and pricing page.
- **Self-Reported Attribution ("How did you hear about us?"):** Unprompted dark-social and brand recall on demo forms.
- **Brand Lift / Unaided Recall:** Quarterly ICP panel check on top 3 CEPs.

## Output Format

Deliver a structured markdown plan matching `templates/output-template.md`:
1. Growth-Stage & 95-5 Buyer-Market Diagnostic
2. Brand vs. Activation Budget Split & Lag-Adjusted Horizon
3. Category Entry Point (CEP) Inventory (>=10 CEPs)
4. Distinctive Brand Asset Brief
5. Non-Last-Click Measurement Scorecard
6. Quality Check

## Quality Check

- [ ] Diagnostic quantifies out-of-market buyer share and current spend bias
- [ ] Budget split states explicit percentages, dollar/unit amounts, and a multi-quarter review horizon
- [ ] At least 10 Category Entry Points are mapped to ICP triggers and memory hooks
- [ ] Distinctive brand assets are scored on Fame and Uniqueness
- [ ] Scorecard includes non-last-click metrics (Share of Search, self-reported attribution, branded demand)

## Common Pitfalls

1. **Judging brand spend on 30-day MQL CPA.** Memory links take quarters to convert into in-market pipeline. *Fix:* Lock a 3–4 quarter review horizon for brand metrics while reviewing activation monthly.
2. **Confusing "gated whitepaper ads" with brand building.** Gated lead-gen forms optimize for cheap CPLs among non-buyers, not mental availability. *Fix:* Put high-value brand creative in-feed without gates.
3. **Hyper-targeting only 5% in-market accounts.** Narrow audience lists drive CPMs up and miss future buyers. *Fix:* Reach the full ICP category buying group with light-buyer frequency caps.
4. **Inconsistent creative assets.** Changing colors, taglines, and formats every campaign prevents memory encoding. *Fix:* Lock 3–5 distinctive assets across every channel.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Sharp, Binet & Field, Lombardo & Weinberg, and Romaniuk
- `templates/output-template.md` — Budget, CEP inventory, and measurement template
- `scripts/check-output.py` — Executable validator enforcing >=10 CEPs, budget split + horizon, and non-last-click metrics

## Related Skills

- **marketing-strategy**: Full-funnel marketing plan consuming this brand/demand split
- **paid-advertising**: Channel-level execution for search and social budgets
- **paid-social-strategy**: In-feed creative and reach optimization for out-of-market buyers
- **attribution**: CRM and self-reported attribution setup
- **gtm-metrics**: Executive reporting cadence and CAC/payback tracking
