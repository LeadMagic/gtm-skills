---
name: devrel-strategy
description: >-
  Build a developer relations (DevRel) growth strategy with 3 North Star metrics
  (Active Dev Users, Time-to-Value, Revenue Influence), a 5-stage Developer
  Journey audit, vanity-metric firewall, Docs-Led & Learn-in-Public calendar,
  and 30/60/365-day rollout plan. Use when launching DevRel, justifying DevRel
  ROI, or fixing developer adoption drop-off.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-led-growth
  tags: [devrel, developer-relations, plg, developer-adoption, time-to-value, documentation]
  related_skills: [developer-gtm, plg-strategy, content-led-growth, tracking-plan, startup-communities]
  frameworks:
    - "Tessa Kriesel — DevRel as a Growth Function (3 North Stars & 5-Stage Journey)"
    - "Mary Thengvall — The Business Value of Developer Relations (Advocate / Community / Evangelist)"
    - "Shawn 'swyx' Wang — Learn in Public & The Rise of the AI Engineer"
---

# DevRel Strategy

## Overview

Developer Relations teams fail and get cut during budget reviews when they operate as an unmeasured conference-and-swag cost center. Tracking GitHub stars, social impressions, or event badge scans without linking to product activation and pipeline leaves leadership unable to defend DevRel headcount.

This skill designs DevRel as a measurable growth function. It anchors the charter on three North Star outcomes, audits drop-off across the five-stage developer journey, enforces a strict vanity-metric firewall, and sequences Docs-Led and Learn-in-Public technical artifacts over a 30/60/365-day rollout.

## When to Use

- User asks to "build a DevRel strategy", "prove DevRel ROI", or "hire our first Developer Advocate"
- Developer signups are growing but API key activation or Time-to-First-Call is stalling
- Executive leadership views DevRel as an expensive awareness or conference team
- Launching an API, SDK, CLI, or AI developer platform needing bottom-up adoption

Do NOT use for:
- General developer pricing or enterprise sales motion — use `developer-gtm`
- Non-developer B2B community programs — use `startup-communities`

## Authoritative Foundations

- **Tessa Kriesel — *DevRel as a Growth Function: A Developer Adoption Playbook* (2026).** Reframes DevRel around three North Stars (**Active Dev Users**, **Time-to-Value**, **Revenue Influence**) and maps friction across the five-stage developer journey (**Discover → Evaluate → Learn → Build → Scale**).
- **Mary Thengvall — *The Business Value of Developer Relations* (Apress, 2018).** Establishes business-goal alignment ("Avocado" / DevRel-Qualified Lead framing) and distinguishes **Developer Advocate** (two-way product/community feedback), **Community Manager** (peer-to-peer ecosystem), and **Developer Evangelist** (outbound technical storytelling).
- **Shawn "swyx" Wang — *Learn in Public* & *The Rise of the AI Engineer*.** Turns real engineering work, starter repos, benchmarks, and debugging notes into compounding developer trust—essential for technical and AI-builder audiences who reject polished marketing fluff.

## Prerequisites

- **Product surface:** API, SDK, CLI, or self-serve sandbox details and current onboarding flow.
- **Business goal:** Primary GTM objective (top-of-funnel adoption, self-serve activation, or enterprise expansion).
- **Baseline telemetry:** Current signup-to-first-API-call conversion or docs traffic if available.

## Step-by-Step Process

### Phase 1: DevRel Charter & Business-Goal Alignment (Thengvall)

1. Tie DevRel directly to 1–2 company-level goals (e.g., *cut Time-to-First-Hello-World from 45m to <5m*, *source 25% of qualified PLG workspaces*).
2. Define role split based on team size (1-person founding Advocate vs. multi-role Advocate / Community / Evangelist pod).
3. Establish the bi-directional Product feedback loop: every advocate must ship structured DX friction reports to Engineering/Product weekly.

### Phase 2: 3-North-Star vs. Vanity-Metric Firewall (Kriesel)

Build a two-column dashboard spec separating **North Stars** from **Vanity Metrics**:
- **North Star 1 — Active Dev Users:** Weekly/Monthly active developers making authenticated API calls, CLI runs, or SDK deployments (not just account signups).
- **North Star 2 — Time-to-Value (TTV):** Median minutes from signup to first successful `200 OK` call or deployed workflow.
- **North Star 3 — Revenue Influence:** Self-serve upgrades, PQLs, and enterprise deals with recorded DevRel touchpoints (docs, OSS repo, workshop, community).
- **Vanity-Metric Firewall:** Explicitly demote social likes, total Discord members, conference badge scans, and raw pageviews to diagnostic/leading-context status only—never headline OKRs.

### Phase 3: 5-Stage Developer Journey Drop-Off Audit

Audit each stage in strict order (**Discover → Evaluate → Learn → Build → Scale**) and instrument concrete analytics events:
1. **Discover:** Developer encounters a benchmark, OSS repo, or technical post (`docs_landing_viewed`, `repo_cloned`).
2. **Evaluate:** Developer checks pricing, limits, and architecture fit (`pricing_viewed`, `sandbox_launched`).
3. **Learn:** Developer reads quickstart or copies first snippet (`quickstart_copied`, `api_key_created`).
4. **Build:** Developer hits first working integration (`first_api_200_ok`, `webhook_verified`).
5. **Scale:** Developer moves to production, invites teammates, or upgrades (`prod_key_active`, `team_member_invited`, `plan_upgraded`).

### Phase 4: Docs-Led & Learn-in-Public Technical Artifact Calendar (swyx)

Schedule high-signal technical artifacts rather than generic blog posts:
- **Docs-Led:** Executable quickstarts (<5 min), copy-paste cURL/SDK recipes, error-code troubleshooting guides.
- **Learn-in-Public:** Working reference apps, reproducible benchmarks, migration guides, and post-mortems of real builder edge cases.

### Phase 5: 30 / 60 / 365-Day Rollout Plan

Assign explicit **owners** and **exit criteria** for:
- **Day 1–30 (Foundation & Friction Removal):** Audit quickstarts, instrument 5-stage events, ship top 3 DX fixes.
- **Day 31–60 (Repeatable Technical Engine):** Launch weekly Learn-in-Public artifact cadence and bi-weekly Product DX review.
- **Day 61–365 (Compounding Ecosystem):** Scale starter templates, community champions, and Revenue Influence attribution.

## Output Format

Deliver a structured markdown strategy matching `templates/output-template.md`:
1. DevRel Charter & Business-Goal Alignment
2. 3-North-Star vs. Vanity-Metric Firewall Dashboard
3. 5-Stage Developer Journey Drop-Off Audit (Discover → Evaluate → Learn → Build → Scale)
4. Docs-Led & Learn-in-Public Technical Artifact Calendar
5. 30/60/365-Day Rollout Plan with Owners
6. Quality Check

## Quality Check

- [ ] All 3 North Stars (Active Dev Users, Time-to-Value, Revenue Influence) have definitions and targets
- [ ] Vanity-metric firewall explicitly demotes non-outcome metrics
- [ ] All 5 journey stages appear in exact order (Discover → Evaluate → Learn → Build → Scale) with analytics events
- [ ] Technical artifact calendar prioritizes runnable code, docs, and Learn-in-Public assets
- [ ] 30/60/365-day rollout plan assigns a named owner role and measurable exit criteria per milestone

## Common Pitfalls

1. **Treating DevRel as "developer marketing with stickers."** Optimizing for booth traffic and swag burns budget without moving Active Dev Users. *Fix:* Enforce the vanity-metric firewall and measure TTV and Revenue Influence.
2. **Sending traffic to broken quickstarts.** Driving Discover traffic into a 40-minute broken onboarding flow wastes every campaign. *Fix:* Fix Learn → Build friction in Days 1–30 before scaling outreach.
3. **Writing high-level thought leadership instead of runnable code.** Developers evaluate tools by copying snippets and checking edge cases. *Fix:* Pair every narrative with a working repo or executable quickstart.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Kriesel, Thengvall, and swyx methodologies
- `templates/output-template.md` — Charter, North Star firewall, 5-stage audit, and 30/60/365 template
- `scripts/check-output.py` — Executable validator enforcing 3 North Stars, 5 ordered stages, firewall, and 30/60/365 owners

## Related Skills

- **developer-gtm**: Commercial pricing, packaging, and sales-assist for developer products
- **plg-strategy**: Broader product-led growth loops and PQL scoring
- **content-led-growth**: Distribution mechanics for technical content
- **tracking-plan**: Event taxonomy implementation for the 5-stage developer funnel
- **startup-communities**: Community governance and champion programs
