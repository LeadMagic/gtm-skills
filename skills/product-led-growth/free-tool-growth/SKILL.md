---
name: free-tool-growth
description: >-
  Use when designing an engineering-as-marketing free interactive web tool
  (calculator, grader, generator, validator) for PLG acquisition. Produces a
  tool-concept scoring matrix, ungated vs. soft-gated CTA bridge, SEO launch
  plan, and maintenance/deprecation governance table.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-led-growth
  tags: [engineering-as-marketing, free-tools, plg, seo, calculators, graders, acquisition]
  related_skills: [plg-strategy, lead-magnets, roi-calculator, seo-strategy, signup-flow-cro]
  frameworks:
    - "Dharmesh Shah & Brian Halligan / HubSpot — Website Grader & Free-Tool Acquisition Flywheel"
    - "Rand Fishkin — Link-Worthy Free Tools & Audience Flywheels"
    - "Eli Schwartz — Product-Led SEO (Utility-Driven Search Assets)"
---

# Free Tool Growth (Engineering-as-Marketing)

## Overview

Blog posts and gated PDFs face rising acquisition costs and AI-search zero-click compression. Interactive free tools—calculators, graders, validators, and generators—attract natural backlinks, rank for high-intent utility queries, and let prospects experience a slice of your product before creating an account. Yet teams often build novelty toys disconnected from their core ICP, slap a hard email gate on step 1, or abandon the tool until it breaks.

This skill builds an engineering-as-marketing acquisition plan: a candidate tool-concept scoring matrix (`Search Demand × Backlink Potential × ICP Adjacency × Build/Maintenance Cost`), an ungated vs. soft-gated report strategy with a contextual CTA bridge into the core product, an SEO and distribution launch plan, and a maintenance/deprecation governance table.

## When to Use

- Evaluating candidate interactive tools (calculators, graders, validators, generators) to launch as acquisition channels
- Designing the conversion bridge from a free utility to a core product signup or demo
- Fixing an existing free tool that gets traffic but fails to convert into qualified pipeline
- Establishing engineering ownership and deprecation criteria for marketing microsites

Do NOT use for:
- Sales-rep-assisted ROI business cases built inside an active deal cycle — use `roi-calculator`
- Static PDFs, checklists, or newsletter lead magnets — use `lead-magnets`

## Authoritative Foundations

- **Dharmesh Shah & Brian Halligan / HubSpot — Website Grader & Free-Tool Flywheel.** Proved that diagnosing a prospect's live asset (website, email deliverability, security posture) in <30 seconds creates immediate "aha" trust and naturally bridges to the paid platform that fixes the uncovered gaps.
- **Rand Fishkin — Link-Worthy Free Tools & Audience Flywheels.** Shows that single-purpose web utilities earn editorial backlinks and social shares at a fraction of paid-media CAC when they solve a recurring workflow pain for practitioners.
- **Eli Schwartz — *Product-Led SEO* (Utility-Driven Search Assets).** Targets mid-to-bottom-of-funnel utility queries where users want an interactive answer rather than a 2,000-word article, pairing clean indexable landing pages with fast tool UX.

## Step-by-Step Process

### Phase 1: Tool-Concept Scoring Matrix (>=3 Candidates)
Score at least 3 candidate tool ideas (1–5 scale) across:
1. **Search Demand & Intent:** Monthly query volume + commercial adjacency.
2. **Backlink & Share Potential:** Likelihood of practitioner/press citations.
3. **ICP Adjacency:** Does the tool user match your paying buyer/champion?
4. **Build & Maintenance Effort (inverted):** Engineering days to ship and ongoing API/hosting cost.

### Phase 2: Gating & CTA Conversion Bridge Design
1. **Ungated Instant Value:** Never gate the input form behind an email wall; deliver the core score, calculation, or validation immediately on screen.
2. **Soft-Gated Deep Output (Optional):** Offer email capture only for a shareable PDF export, historical monitoring, or bulk CSV processing.
3. **Contextual Product Bridge:** Map each diagnostic failure or result state to a specific 1-click CTA into the core product (e.g., *"Fix these 3 SPF/DMARC errors automatically in [Product]"*).

### Phase 3: SEO, Schema & Distribution Launch Plan
Define the indexable URL structure (`/tools/<slug>`), `SoftwareApplication` / `WebApplication` JSON-LD schema, internal linking from high-traffic blog/comparison pages, and launch channels (Product Hunt, newsletter swaps, partner embeds, Reddit/community).

### Phase 4: Build, Maintenance & Deprecation Governance
Assign an explicit **Engineering Owner**, **GTM Owner**, **Monthly Hosting/API Cost Cap**, **SLA Uptime Target**, and **Deprecation Trigger** (e.g., <500 monthly active uses or <5 signups/month after 6 months).

## Output Format

Deliver a complete plan matching `templates/output-template.md`:
1. Tool-Concept Scoring Matrix (>=3 Candidates)
2. Selected Tool Architecture & Gating / CTA Bridge
3. SEO & Distribution Launch Plan
4. Build, Maintenance & Deprecation Governance Table
5. Quality Check

## Quality Check

- [ ] Scoring matrix evaluates >=3 candidate tools across demand, backlinks, ICP fit, and build cost
- [ ] Gating strategy delivers instant ungated value and specifies a contextual product CTA bridge
- [ ] SEO/distribution plan covers URL/schema, internal links, and launch channels
- [ ] Governance table assigns engineering + GTM owners, cost limits, and deprecation triggers

## Common Pitfalls

1. **Gating the tool behind a 5-field lead form before showing any result.** Kills viral sharing and bounces >80% of search visitors. *Fix:* Show the interactive result immediately; soft-gate only exports or ongoing alerts.
2. **Building a cute calculator that attracts non-ICP students or consumers.** High traffic with zero pipeline wastes engineering cycles. *Fix:* Weight ICP Adjacency 2x in the scoring matrix.
3. **Treating the tool as a one-off hackathon with no maintenance owner.** Broken APIs and stale benchmarks hurt brand credibility. *Fix:* Lock an Engineering Owner and 6-month deprecation review date before writing code.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of HubSpot Website Grader flywheel, Fishkin link-worthy utilities, and Schwartz Product-Led SEO
- `templates/output-template.md` — Free-tool growth specification template with scoring matrix, CTA bridge, launch plan, and governance table
- `scripts/check-output.py` — Executable validator enforcing >=3 scored tool candidates, gating/CTA bridge, SEO launch plan, and maintenance/cost owner table

## Related Skills

- **plg-strategy**: Overall product-led acquisition, activation, and monetization loop
- **lead-magnets**: Non-interactive downloadable templates and static lead magnets
- **roi-calculator**: Deal-stage financial justification calculators for sales teams
- **seo-strategy**: Keyword clustering and authority building supporting free tools
- **signup-flow-cro**: Optimizing the signup screen after the free-tool CTA click
