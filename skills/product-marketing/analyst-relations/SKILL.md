---
name: analyst-relations
description: >-
  Use when planning B2B industry analyst relations, preparing Gartner Magic
  Quadrant, Forrester Wave, or IDC MarketScape briefings, or running analyst
  inquiry prep. Produces a 12-month coverage map, 10-slide briefing outline,
  inquiry Q&A sheet with GA/committed-dated/exploratory labels, and feedback log.
  Triggers on: "analyst relations", "Gartner briefing", "Forrester Wave", "IDC
  MarketScape", "analyst inquiry", "Magic Quadrant prep", "AR strategy".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-marketing
  tags: [analyst-relations, gartner, forrester, idc, product-marketing, enterprise]
  related_skills: [positioning-messaging, competitive-intel, win-loss-analysis, gtm-leadership, product-launch-play]
  frameworks:
    - "Carter Lusher / SageCircle — Analyst Influence & Tiering Methodology"
    - "Gartner — Magic Quadrant Methodology & Vendor Briefing Guidelines"
    - "Forrester — The Forrester Wave Methodology & Briefing Rules"
    - "IDC — IDC MarketScape Methodology"
    - "Play Bigger (Ramadan, Peterson, Lochhead, Maney) — Category Narrative for Analysts"
---

# Analyst Relations

## Overview

Enterprise buyers consult Gartner, Forrester, and IDC during shortlist formation and late-stage de-risking. Treating analyst relations as a last-minute PR pitch fails because analysts evaluate **verifiable product execution, customer proof, and roadmap credibility** under strict briefing rules. This skill builds a 12-month **Analyst Relations Operating Package** with coverage tiering, a 10-slide briefing narrative, an inquiry Q&A prep sheet, and a post-briefing feedback log.

## When to Use

- Building a 12-month analyst coverage map across Tier 1–3 firms and boutiques
- Preparing for a Gartner Magic Quadrant, Forrester Wave, or IDC MarketScape briefing
- Coaching executives on **Briefing** (vendor-led update) vs **Inquiry** (analyst-led Q&A) rules
- Auditing roadmap and competitive claims so every future capability carries an honest status label
- Logging post-briefing analyst feedback and scheduling follow-up proof points

Do not use for journalist/press pitches — use `earned-media-pr`. Do not use for peer-review sites like G2 — use `review-platforms`.

## Authoritative Foundations

- **Carter Lusher / SageCircle — Analyst Influence & Tiering Methodology** — Prioritizes analyst coverage by measurable deal-cycle influence (Tier 1 shortlist gatekeepers, Tier 2 domain specialists, Tier 3 emerging voices) rather than vanity firm logos.
- **Gartner — Magic Quadrant Methodology & Vendor Briefing Guidelines** — Enforces strict separation between General Availability (GA) capabilities and future roadmap commitments, requiring verifiable customer references and dated evidence.
- **Forrester — The Forrester Wave Methodology & Briefing Rules** — Structures briefings around customer outcomes, architecture differentiation, and transparent product limitations rather than marketing superlatives.
- **IDC — IDC MarketScape Methodology** — Weights multi-year strategy alignment alongside current execution capabilities and buyer-perceived value.
- **Play Bigger (Ramadan, Peterson, Lochhead, Maney) — Category Narrative for Analysts** — Frames why an existing market category is fracturing before introducing the vendor's differentiated POV.

## Step-by-Step Process

### Phase 1: Build the 12-Month Coverage & Relevance-Tier Map
Score target analysts into **Tier 1** (direct enterprise RFP/shortlist influence), **Tier 2** (technical/vertical validation), and **Tier 3** (emerging category voices). Map cadence (Briefing vs Inquiry), primary evaluation vehicle, and internal executive owner.

### Phase 2: Structure the 10-Slide Briefing Narrative
Draft a tight **10-slide maximum** briefing deck outline covering: (1) Category Shift, (2) Target ICP & Pain, (3) Product Architecture, (4) Differentiated Capabilities (GA), (5) Customer Proof & Metrics, (6) Competitive Landscape, (7) Packaging & GTM Motion, (8) Roadmap (`GA` / `Committed-Dated` / `Exploratory`), (9) Customer Reference Plan, (10) Open Questions for Analyst Feedback.

### Phase 3: Prepare Inquiry vs Briefing Q&A & Feedback Log
Explicitly document the **Briefing vs Inquiry** distinction (Briefing = one-way vendor update; Inquiry = interactive analyst guidance under NDA/subscription). Write **5 Strengths** (with dated customer citations) and **5 Candid Roadmap / Limitation Answers** where every future claim is explicitly tagged `GA`, `Committed-Dated (YYYY-QN)`, or `Exploratory`. Include a **Post-Briefing Feedback Log** and an explicit **Non-Endorsement / Analyst-Independence Statement**.

## Output Format

Deliver a structured Markdown AR package matching `templates/output-template.md`:
- **Non-Endorsement & Independence Statement:** Explicit acknowledgment that analysts do not endorse vendors and coverage is independent.
- **12-Month Analyst Coverage & Relevance-Tier Map:** Analyst/Firm, Tier (1–3), Deal Influence Rationale, Cadence (Briefing vs Inquiry), Owner.
- **Briefing vs Inquiry Protocol:** Explicit behavioral rules differentiating both formats.
- **10-Slide Briefing Narrative Outline:** Numbered slides `1` to `10` (strictly <=10 slides).
- **Inquiry Q&A Prep Sheet (5 Strengths & 5 Candid Limitations/Roadmap):** Every roadmap item labeled `GA`, `Committed-Dated`, or `Exploratory`; every comparison claim includes a dated citation.
- **Post-Briefing Feedback Log:** Date, analyst takeaway, follow-up proof asset, due date.

## Quality Check

- Briefing narrative contains **<= 10 slides** (numbered 1–10 max).
- Every roadmap or future capability item is explicitly labeled `GA`, `Committed-Dated`, or `Exploratory` (no unlabeled future promises).
- Every competitive or market comparison claim includes a dated citation (`YYYY-MM-DD` or `YYYY-QN`).
- Explicit **Non-Endorsement / Analyst-Independence Statement** is present.
- **Briefing** and **Inquiry** formats are explicitly distinguished.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic checks pass.

## Common Pitfalls

- **Pitching vaporware as GA:** Analysts penalize credibility severely if a "live" feature turns out to be 6 months from beta.
- **Using a 35-slide sales deck for a 30-minute briefing:** Analysts want dense architecture, customer proof, and roadmap clarity in <=10 slides.
- **Treating an Inquiry like a Briefing:** Wasting a paid 30-minute Inquiry slot reading slides forfeits the analyst's candid market feedback.
- **Implying analyst endorsement:** Never claim Gartner, Forrester, or IDC "recommends" or "endorses" your product.

## Execution Artifacts

- `references/framework-notes.md` — SageCircle tiering rules, Briefing vs Inquiry playbook, and worked hypothetical AR prep excerpt.
- `templates/output-template.md` — Fillable Analyst Relations package template.
- `scripts/check-output.py` — Deterministic validator checking slide count <=10, roadmap labels, dated citations, briefing vs inquiry distinction, and non-endorsement statement.

## Related Skills

- `category-design-narrative` — Craft the category POV that anchors Slide 1 of the analyst briefing.
- `positioning-messaging` — Align analyst narrative with core product positioning.
- `competitive-intel` — Supply dated, evidence-backed competitive comparisons.
- `win-loss-analysis` — Feed buyer shortlist and analyst-influence data into Tier 1–3 scoring.
- `gtm-leadership` — Coordinate executive spokesperson readiness for Tier 1 briefings.
