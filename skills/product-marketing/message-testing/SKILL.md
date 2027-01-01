---
name: message-testing
description: >-
  Design and execute B2B SaaS message testing using 5-Second tests, ICP panel
  screening, single-axis variant matrices, VoC message mining, and verbatim
  theme scoring. Use when validating homepage hero copy, positioning shifts,
  category framing, or outbound messaging before shipping.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-marketing
  tags: [message-testing, positioning, copywriting, voc, wynter, 5-second-test]
  related_skills: [positioning-messaging, landing-page-copy, customer-research, copywriting, a-b-testing]
  frameworks:
    - "Peep Laja (CXL / Wynter) — 5-Second Test & ICP Message Testing"
    - "Emily Kramer (MKT1) — Positioning Process & Story Stack"
    - "Anthony Pierri & Rob Kaminski (FletchPMM) — Positioning Formula & Segment Framing"
    - "Joanna Wiebe (Copyhackers) — Voice-of-Customer Message Mining"
---

# Message Testing

## Overview

Most B2B SaaS teams ship homepage rewrites based on internal stakeholder consensus or run underpowered A/B tests that take months to reach significance on low-traffic pages. Both paths waste quarters of pipeline because internal teams suffer from the curse of knowledge and cannot tell whether an actual buyer understands what the product does in five seconds.

This skill builds an end-to-end message testing system before you commit engineering or paid spend. It pairs qualitative VoC mining with structured ICP panel testing so you isolate comprehension, relevance, and believability separately and ship copy backed by buyer verbatims.

## When to Use

- User asks to "test our messaging", "validate homepage copy", or "run a Wynter test"
- User is launching a new product, category frame, or positioning shift and needs buyer validation
- User has high bounce rates or low demo conversion despite steady qualified traffic
- User wants to compare mature vs. immature segment framing before a site rewrite

Do NOT use for:
- Writing full landing page wireframes from scratch — use `landing-page-copy`
- Running statistical traffic split tests after copy is live — use `a-b-testing`
- Broad discovery interviews without candidate copy — use `customer-research`

## Authoritative Foundations

- **Peep Laja (CXL / Wynter) — 5-Second Test & ICP Message Testing.** Separates message evaluation into clarity/comprehension, value/relevance, and differentiation/believability using verified ICP panels rather than general consumer crowds. Applied directly in the survey instrument and scoring thresholds.
- **Emily Kramer (MKT1) — Positioning Process & Story Stack.** Connects ICP, problem, solution, and proof into a repeatable Story Stack so every test variant traces back to a strategic positioning hypothesis rather than random headline wordsmithing.
- **Anthony Pierri & Rob Kaminski (FletchPMM) — Positioning Formula & Mature vs. Immature Segment Framing.** Distinguishes mature categories (lead with differentiator/use-case) from immature categories (lead with capability/problem) and enforces single-axis headline testing.
- **Joanna Wiebe (Copyhackers) — Voice-of-Customer (VoC) Message Mining.** Extracts exact buyer phrases, anxieties, and desired outcomes from call transcripts, reviews, and support logs to seed test variants with customer language.

## Prerequisites

- **Target ICP definition:** Firmographics (company size, industry), buyer persona (title, seniority), and buying context.
- **Baseline asset:** Current homepage hero, landing page, or outbound sequence being tested.
- **VoC inputs (optional but recommended):** 5–10 sales call transcripts, G2/C2 reviews, or win/loss notes.

## Step-by-Step Process

### Phase 1: VoC Mining & Story Stack Alignment

1. Audit VoC sources (calls, reviews, support tickets) using Joanna Wiebe's message-mining tags: *Pain/Friction*, *Desired Outcome*, *Switching Trigger*, and *Skepticism/Objection*.
2. Map the MKT1 Story Stack (Audience → Pain → Capability → Differentiator → Proof) to identify which layer of the narrative is weakest.
3. Classify the target market per FletchPMM:
   - **Mature segment:** Buyers already know the category exists; test differentiation and workflow fit.
   - **Immature segment:** Buyers do not yet have a budget line or category label; test problem clarity and primary capability.

### Phase 2: Single-Axis Variant Matrix

Build at least 2 (ideally 3) variants where **only one strategic axis changes per variant** (e.g., Category Anchor vs. Pain-Led vs. Outcome-Led). Keep visual layout, social proof logos, and CTA constant so copy—not design—drives the delta.

| Variant ID | Axis Tested | Segment Framing | Headline + Subhead Hypothesis | Success Criterion |
|---|---|---|---|---|
| `V1 (Control)` | Baseline | Current live copy | Establishes comprehension/relevance floor | Baseline score |
| `V2` | Pain / Trigger | Immature or aware | Leads with cost of status quo | +15% comprehension |
| `V3` | Differentiator | Mature / comparison | Leads with unique mechanism vs. alternatives | +15% believability |

### Phase 3: ICP Respondent Panel & Screener Spec

Define strict screener rules so non-buyers cannot pollute scores:
- **Include:** Exact title/function, company headcount/ARR band, active tool stack or workflow ownership.
- **Exclude:** Students, agencies/consultants (unless ICP), competitors, and respondents failing a domain-knowledge check question.
- **Sample size:** Minimum 15–20 verified ICP respondents per variant cell for directional qualitative saturation (30+ for high-stakes rebrands).

### Phase 4: 5-Second & Section-by-Section Survey Instrument

Run a two-part instrument:
1. **5-Second Exposure (unprompted recall):** Show above-the-fold hero for 5 seconds, hide it, and ask: *"What does this company do?"* and *"Who is this for?"*
2. **Untimed Section Review (1–5 Likert + open text):** Score **Comprehension** ("I immediately understand what this product does"), **Relevance** ("This solves a priority problem for my team"), and **Believability** ("I trust the claims and proof on this page"), plus one open-ended *"What felt unclear or unbelievable?"*

### Phase 5: Verbatim Theme Scoring & Ship/Rework Memo

1. Code every verbatim response into themes (e.g., `jargon_confusion`, `missing_proof`, `wrong_persona`, `strong_pain_match`) with frequency counts.
2. Calculate mean and top-2-box (% 4 or 5) scores separately for Comprehension, Relevance, and Believability per variant.
3. Apply decision rules:
   - **Ship:** Comprehension >= 4.0/5, Relevance >= 3.8/5, Believability >= 3.6/5, and zero recurring `jargon_confusion` blockers.
   - **Rework:** Comprehension < 3.8 (clarity failure — rewrite headline/subhead) or Believability < 3.5 (proof failure — add quantified customer evidence, mechanism detail, or product UI).
4. Produce the final Homepage Hero Rewrite incorporating winning VoC phrases.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Context & Market Maturity Diagnosis
2. Message Hypothesis & Single-Axis Variant Matrix (>=2 variants)
3. ICP Respondent Panel & Screener Specification
4. 5-Second & Section Survey Instrument (Comprehension, Relevance, Believability)
5. Verbatim Theme Scoring Report
6. Ship/Rework Decision Memo & Homepage Hero Rewrite

## Quality Check

- [ ] At least 2 distinct message variants test a single strategic axis each
- [ ] Market maturity framing (mature vs. immature) is explicitly stated
- [ ] ICP screener includes both inclusion rules and disqualification checks
- [ ] Comprehension, Relevance, and Believability are scored in separate sections
- [ ] Verbatim themes include frequency counts and representative buyer quotes (labeled as examples if simulated)
- [ ] Decision memo states a clear Ship / Rework / Kill verdict with a concrete hero rewrite

## Common Pitfalls

1. **Testing multi-variable rewrites at once.** Changing headline, layout, pricing, and CTA simultaneously makes it impossible to know what moved the score. *Fix:* Lock design and CTA; test one narrative axis per variant.
2. **Polling internal teams or generic crowds.** Colleagues know your internal jargon; consumer panels do not feel the B2B pain. *Fix:* Enforce role, company-size, and workflow screener gates.
3. **Collapsing clarity and persuasion into one score.** A headline can be crystal clear yet irrelevant, or exciting yet unbelievable. *Fix:* Score Comprehension, Relevance, and Believability independently.
4. **Shipping clever slogans over buyer vocabulary.** Abstract metaphors fail the 5-Second Test. *Fix:* Pull exact nouns and verbs from VoC message mining.

## Execution Artifacts

- `references/framework-notes.md` — Detailed methodology notes for CXL/Wynter, MKT1, FletchPMM, and Copyhackers VoC mining
- `templates/output-template.md` — Structured deliverable shell with `[placeholder]` tokens
- `scripts/check-output.py` — Executable validator enforcing variants, screener, separate scoring sections, and substantive content

## Related Skills

- **positioning-messaging**: Upstream strategic positioning before testing copy variants
- **landing-page-copy**: Downstream full-page copywriting once hero messaging wins
- **customer-research**: Qualitative discovery to gather raw VoC transcripts
- **copywriting**: Line-level conversion copywriting and CTA refinement
- **a-b-testing**: Live traffic experimentation after qualitative message validation
