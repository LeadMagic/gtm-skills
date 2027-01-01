---
name: category-design-narrative
description: >-
  Use when defining a new market category, crafting a Strategic Narrative or
  Category POV, screening category names for trademark clearance, or planning a
  90-day lightning strike. Produces a Category POV one-pager, old-vs-new game
  table, naming screen checklist, and 90-day mobilization calendar. Triggers on:
  "category design", "category POV", "strategic narrative", "old game new game",
  "lightning strike", "category naming", "Play Bigger".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-marketing
  tags: [category-design, strategic-narrative, product-marketing, positioning, launch]
  related_skills: [positioning-messaging, analyst-relations, earned-media-pr, content-distribution, product-launch-play, competitive-intel]
  frameworks:
    - "Play Bigger (Ramadan, Peterson, Lochhead & Maney) — Category Design & Lightning Strikes"
    - "Category Pirates (Lochhead, Yoon & Cole) — Category Creation & Obviousness"
    - "Geoffrey Moore — Crossing the Chasm (Bowling Alley & Beachhead)"
    - "Andy Raskin — Strategic Narrative (Old Game vs. New Game)"
---

# Category Design Narrative

## Overview

Competing as "better, faster, cheaper" inside someone else's category traps companies in feature comparisons and margin compression. Category design reframes the market problem before pitching the product. This skill produces an executive **Category POV One-Pager**, an **Old Game vs. New Game** contrast table, a **Category Naming Screen Checklist** (with a formal trademark-counsel gate), and a dated **90-Day Lightning-Strike Mobilization Calendar**.

## When to Use

- Launching a product that bridges or replaces two legacy software categories
- Rewriting homepage, keynote, and sales-deck messaging around a market shift
- Screening candidate 2–4 word category labels before committing brand budget
- Planning a coordinated 90-day "lightning strike" across product, PR, analysts, and field sales
- Aligning leadership on the "category enemy" and quantified cost of the status quo

Do not use for tactical product-level value propositions within an established category — use `positioning-messaging`. Do not use for multi-channel campaign amplification — use `content-distribution`.

## Authoritative Foundations

- **Play Bigger (Ramadan, Peterson, Lochhead & Maney) — Category Design & Lightning Strikes** — Establishes the POV discipline (problem, category blueprint, ecosystem mobilization) and concentrated 90-day lightning strikes to own the category mindshare.
- **Category Pirates (Lochhead, Yoon & Cole) — Category Creation & Obviousness** — Distinguishes category creation from brand competition ("different, not better") and emphasizes naming a specific, buyer-memorable problem.
- **Geoffrey Moore — Crossing the Chasm (Bowling Alley & Beachhead)** — Grounds category expansion in a tightly bounded initial beachhead segment before scaling to adjacent verticals.
- **Andy Raskin — Strategic Narrative (Old Game vs. New Game)** — Structures the narrative around an undeniable world shift, winners vs. losers, a Promised Land, and obstacles that the new category resolves.

## Step-by-Step Process

### Phase 1: Draft the Category POV One-Pager
Lock a single **2–4 word Category Label** (concise, noun-phrase, buyer-legible). Define the **Category Enemy** (the broken legacy paradigm, not a single competitor), build an **Old Game vs. New Game** table with at least **5 paired contrast rows**, quantify the **Cost of Status Quo** (explicitly labeled as an example or assumption), and state the **Promised Land** + **Beachhead Segment**.

### Phase 2: Run the Category Naming Screen Checklist
Evaluate the proposed 2–4 word label across three gates:
1. **Linguistic & Buyer Clarity:** Immediately understood by the target buyer without jargon.
2. **Market Confusion Screen:** Distinct from existing Gartner/Forrester categories and competitor trademarks.
3. **Trademark & Legal Counsel Clearance Gate:** Formal handoff to qualified trademark/IP counsel before public use *(non-legal-advice note: this checklist is a marketing screen, not legal advice)*.

### Phase 3: Build the 90-Day Lightning-Strike Mobilization Calendar
Schedule dated milestones (`YYYY-MM-DD`) across Days 1–30 (Asset & Analyst Seeding), Days 31–60 (Launch Strike & Earned Media), and Days 61–90 (Field Enablement & Customer Proof), tying every milestone directly to the core **Category POV Asset**.

## Output Format

Deliver a structured Markdown narrative package matching `templates/output-template.md`:
- **Category POV One-Pager:** 2–4 word Category Label, Beachhead ICP, Category Enemy, Cost of Status Quo (labeled example/assumption), Promised Land.
- **Old Game vs. New Game Contrast Table:** >= 5 paired rows across Shift Dimension, Old Game, and New Game.
- **Category Naming Screen Checklist:** Linguistic check, confusion check, trademark-counsel clearance gate, and non-legal-advice note.
- **90-Day Lightning-Strike Mobilization Calendar:** Dated milestones (`YYYY-MM-DD`), channel, owner, and explicit link to the core Category POV asset.

## Quality Check

- Category Label is a single **2–4 word** phrase.
- Old Game vs. New Game table has **>= 5 paired rows**.
- Quantified Cost of Status Quo is explicitly labeled as an **example** or **assumption**.
- Trademark/legal counsel clearance gate and non-legal-advice note are present.
- Lightning-Strike Calendar includes dated (`YYYY-MM-DD`) milestones tied to the core POV asset.
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic checks pass.

## Common Pitfalls

- **8-word mouthful category names:** If a buyer cannot say it in one breath on an earnings call or RFP, shorten it to 2–4 words.
- **Naming a competitor as the Category Enemy:** Attack the legacy *way of working*, not a single vendor — otherwise you validate their category.
- **Skipping trademark clearance until after launch:** Rebranding a category name 6 months post-launch destroys SEO and analyst momentum.
- **Spreading launch budget evenly over 12 months:** Concentrate energy into a 90-day lightning strike anchored by one flagship POV asset.

## Execution Artifacts

- `references/framework-notes.md` — Raskin narrative arc, Play Bigger lightning-strike rules, and worked hypothetical Category POV excerpt.
- `templates/output-template.md` — Fillable Category Design Narrative template.
- `scripts/check-output.py` — Deterministic validator checking 2–4 word label, >=5 contrast rows, example-labeled cost, legal gate, and dated calendar.

## Related Skills

- `positioning-messaging` — Translate the Category POV into product-level positioning and messaging.
- `analyst-relations` — Seed the Category POV with Gartner, Forrester, and IDC analysts.
- `content-distribution` — Amplify the Category POV across earned, owned, and social channels during the lightning strike.
- `product-launch-play` — Coordinate the GTM launch checklist alongside the lightning strike.
- `competitive-intel` — Map incumbent "Old Game" weaknesses to buyer proof points.
