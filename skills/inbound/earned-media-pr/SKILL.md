---
name: earned-media-pr
description: >-
  Use when planning earned media outreach, scoring announcement newsworthiness,
  building a journalist beat target map, writing a <=150-word reporter pitch, or
  setting up a newsjacking approval flow. Produces a newsworthiness scorecard,
  public-channel beat map, 150-word pitch, press skeleton, and newsjacking
  rubric. Triggers on: "earned media", "PR pitch", "press release", "reporter
  pitch", "media list", "embargo vs exclusive", "newsjacking".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: inbound
  tags: [pr, earned-media, media-relations, press-release, inbound]
  related_skills: [category-design-narrative, analyst-relations, product-launch-play, content-marketing, co-marketing]
  frameworks:
    - "Cision — State of the Media Report (Reporter Pitch Preferences)"
    - "Muck Rack — State of PR & Journalist Outreach Research"
    - "David Meerman Scott — The New Rules of Marketing & PR"
    - "Ann Handley — Everybody Writes"
---

# Earned Media PR

## Overview

Reporters delete 90%+ of pitches because they read like product brochures, exceed 200 words, or lack a verifiable news hook. This skill builds an **Earned Media & PR Execution Package** grounded in journalist-survey data: a **Newsworthiness Angle Scorecard**, a **Media & Beat Target Map** using public outlet contact channels (never harvested personal emails), a **<= 150-Word Reporter Pitch**, an **Embargo vs. Exclusivity** protocol, a **Press Announcement Skeleton**, and a **Newsjacking Decision Rubric & Spokesperson Approval Flow**.

## When to Use

- Preparing a funding, product-launch, research-report, or customer-milestone announcement
- Building a beat-aligned media target list using public newsroom/masthead URLs
- Writing concise <= 150-word pitches with subject-line variants for specific reporters
- Deciding between an **exclusive** (single outlet first) vs. an **embargo** (coordinated release)
- Establishing a rapid newsjacking rubric and executive spokesperson sign-off flow

Do not use for Gartner/Forrester analyst briefings — use `analyst-relations`. Do not use for owned blog posts — use `content-marketing`.

## Authoritative Foundations

- **Cision — State of the Media Report (Reporter Pitch Preferences)** — Documents why journalists reject pitches (irrelevant beat, promotional hype, missing data/sources) and why concise pitches under 150–200 words with ready-to-use data assets win replies.
- **Muck Rack — State of PR & Journalist Outreach Research** — Establishes optimal pitch timing, subject-line clarity, beat-matching discipline, and transparent embargo/exclusive etiquette.
- **David Meerman Scott — The New Rules of Marketing & PR** — Codifies real-time newsjacking and buyer-centric storytelling over self-congratulatory press releases.
- **Ann Handley — Everybody Writes** — Enforces concrete, jargon-free prose that strips hype superlatives (*revolutionary*, *industry-leading*, *groundbreaking*) in favor of specific proof.

## Step-by-Step Process

### Phase 1: Score Newsworthiness & Map Beats (Public Channels Only)
Score the story across **Timeliness**, **Data/Proof**, **Market Impact**, and **Visual/Spokesperson Asset** before pitching. Build the **Media & Beat Target Map** with Outlet, Beat Rationale, Recent Relevant Story, and **Public Contact-Channel URL** (`https://...` newsroom tips page or public outlet masthead — **never** scraped or guessed personal emails).

### Phase 2: Draft the <= 150-Word Pitch & Press Announcement Skeleton
Write **3 Subject Line Variants** and a strictly bounded pitch body (**<= 150 words**) containing exactly:
1. **One News Hook** (why this matters to their beat today)
2. **One Verifiable Proof Point** (dated metric or named customer/dataset, labeled as an example in templates)
3. **One Asset / Interview Offer** (embargoed data brief, executive interview, or demo)

Explicitly state whether the pitch offers **Exclusivity** (one outlet gets sole advance access) or an **Embargo** (multiple outlets agree not to publish before a fixed timestamp). Strip all hype superlatives and unsubstantiated performance claims.

### Phase 3: Configure Newsjacking Rubric & Spokesperson Approval Flow
Define the 4-criteria **Newsjacking Decision Rubric** (Beat Fit, Genuine Expertise, Speed-to-Comment <4 hours, Brand Safety) and a 3-step **Spokesperson Approval Flow** (PR Draft -> Legal/Comms Check -> Spokesperson Sign-Off).

## Output Format

Deliver a structured Markdown PR package matching `templates/output-template.md`:
- **Newsworthiness Angle Scorecard:** Criteria, score, and go/no-go threshold.
- **Media & Beat Target Map:** Outlet, Beat Rationale, Public Contact-Channel URL (`https://...`).
- **Embargo vs. Exclusivity Protocol:** Explicit distinction and selected release strategy.
- **Reporter Pitch (<= 150 Words) & Subject Lines:** 3 subject line variants + fenced pitch block (`<!-- PITCH_START --> ... <!-- PITCH_END -->`).
- **Press / News Announcement Skeleton:** Headline, dateline, lead, proof quote, boilerplate.
- **Newsjacking Rubric & Spokesperson Approval Flow:** Decision matrix and sign-off SLA.

## Quality Check

- Pitch body between `<!-- PITCH_START -->` and `<!-- PITCH_END -->` is **<= 150 words**.
- Pitch includes one **News Hook**, one **Verifiable Proof Point**, and one **Asset / Interview Offer**.
- Deliverable explicitly distinguishes **Embargo** vs. **Exclusivity**.
- Media Target Map uses public `https://` contact-channel URLs and contains **zero** personal email addresses.
- Zero hype superlatives (no promotional adjectives) or unsubstantiated performance claims; every objective claim must pass FTC advertising substantiation hygiene (verifiable evidence on file before pitching).
- Run `scripts/check-output.py <deliverable.md>` to verify all deterministic rules pass.

## Common Pitfalls

- **Spray-and-pray personal email blasts:** Scraping personal emails destroys domain reputation and alienates reporters; use public newsroom/masthead channels or opt-in media databases.
- **Confusing an embargo with an exclusive:** Promising "exclusive" access to three reporters simultaneously permanently burns trust.
- **Hype-adjective soup:** Promotional adjectives like *revolutionary* or *groundbreaking* signal zero substance and trigger instant deletion.
- **Pitching without a spokesperson ready:** Never send a pitch unless your executive spokesperson has calendar blocks held for interviews that week.

## Execution Artifacts

- `references/framework-notes.md` — Cision/Muck Rack pitch benchmarks, Embargo vs Exclusivity rules, and worked hypothetical pitch example.
- `templates/output-template.md` — Fillable Earned Media & PR package template.
- `scripts/check-output.py` — Deterministic validator enforcing <=150-word pitch count, public URLs (no personal emails), hype-word ban, and embargo/exclusivity check.

## Related Skills

- `category-design-narrative` — Supply the Category POV and market-shift narrative for flagship PR strikes.
- `analyst-relations` — Coordinate analyst briefings alongside major press announcements.
- `product-launch-play` — Synchronize earned media dates with product GA and GTM launch milestones.
- `content-marketing` — Turn earned media hooks into owned thought-leadership articles.
- `co-marketing` — Co-pitch joint customer or partner announcements.
