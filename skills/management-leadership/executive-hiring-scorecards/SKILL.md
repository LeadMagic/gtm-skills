---
name: executive-hiring-scorecards
description: >-
  Use when hiring a VP Sales, CMO, CCO, VP RevOps, or CRO and building an
  outcome-based executive scorecard. Produces a Role Mission, 5+ measurable
  12-month outcomes, weighted 1-5 competency rubric, non-redundant interview
  loop, bar-raiser calibration, and Topgrading reference script.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: management-leadership
  tags: [executive-hiring, scorecard, vp-sales, cro, cmo, topgrading, structured-interview]
  related_skills: [gtm-recruiting, gtm-role-descriptions, executive-compensation, team-management, employment-compliance]
  frameworks:
    - "Geoff Smart & Randy Street — Who: The A Method for Hiring (Scorecards)"
    - "Brad Smart — Topgrading (Chronological Career & Reference Triangulation)"
    - "Google re:Work — Structured Behavioral Interviewing & Hiring Committees"
---

# Executive Hiring Scorecards

## Overview

Executive GTM mis-hires cost 12–18 months of missed ARR and team churn. Most hiring failures happen before the first interview: founders write vague wish-list job descriptions ("proven builder, strategic thinker") instead of measurable 12-month outcomes, and five interviewers ask the same surface-level questions without calibrated behavioral rubrics.

This skill builds an outcome-based VP/C-suite GTM hiring scorecard (VP Sales, CMO, CCO, VP RevOps, CRO) with a crisp Role Mission, at least 5 measurable 12-month outcomes, a weighted 1–5 competency rubric, a non-redundant structured interview-loop matrix, bar-raiser calibration rules, and a Topgrading/TORC reference-check triangulation script.

> **Compliance Note:** This scorecard is an operational hiring framework, not legal advice. Have HR or employment counsel review interview questions and reference scripts for local EEO, pay-transparency, and employment-law compliance before use.

## When to Use

- Hiring a VP Sales, CMO, CCO, VP RevOps, or CRO
- Replacing a generic job description with a measurable 12-month executive scorecard
- Structuring a multi-interviewer loop so each panelist tests distinct competencies
- Preparing chronological career and TORC reference-check calls for finalists

Do NOT use for:
- Frontline AE/SDR/CSM hiring or general recruiting pipelines — use `gtm-recruiting` or `gtm-role-descriptions`
- Designing executive OTE, equity, and severance packages — use `executive-compensation`

## Authoritative Foundations

- **Geoff Smart & Randy Street — *Who: The A Method for Hiring* (Scorecards & TORC).** Defines an executive role by its **Mission**, **5–8 Measurable Outcomes**, and **Competencies** before sourcing begins, then validates claims via **Threat of Reference Check (TORC)** ("What would [Boss Name] say when we call them?").
- **Brad Smart — *Topgrading* (Chronological Career & Reference Triangulation).** Walks each past role chronologically (highs, lows, boss rating, reason for leaving) and triangulates finalist claims through candidate-arranged reference calls with former managers and peers.
- **Google re:Work — Structured Behavioral Interviewing & Hiring Committees.** Eliminates halo bias by assigning each interviewer distinct rubric dimensions, scoring 1–5 against anchored behaviors independently before debriefing, and requiring a calibrated bar-raiser sign-off.

## Step-by-Step Process

### Phase 1: Role Mission & 12-Month Measurable Outcomes
1. **Role Mission (2–3 sentences):** State why this executive seat exists right now, the stage/ARR context, and the primary business inflection required.
2. **>=5 Measurable 12-Month Outcomes:** Write specific, verifiable outcomes with numeric targets and deadlines (e.g., *Scale Net New ARR from $12M to $24M by Q4 while keeping CAC Payback <= 15 months*).

### Phase 2: Weighted Competency Rubric (1–5 Behavioral Anchors)
Select 5–6 role-critical competencies (sums to `100%` weight) and define concrete `1 (Miss)`, `3 (Meets Bar)`, and `5 (Exceptional)` behavioral anchors so interviewers grade evidence rather than charisma.

### Phase 3: Non-Redundant Interview Loop & Bar-Raiser Calibration
Assign each panelist (CEO, CFO/Peer VP, Functional Skip-Level, Board/Bar-Raiser) distinct competencies and specific behavioral prompts. Enforce independent written score submission before the debrief meeting; any `1` or `2` on a >=25% weighted competency is an automatic no-hire unless explicitly overridden by the Bar-Raiser + CEO.

### Phase 4: Topgrading / TORC Reference Triangulation Script
Run 3–4 structured reference calls (at least 2 former direct bosses, 1 peer, 1 direct report) using Smart's TORC framing and calibrated rating prompts ("On a 1–10 scale vs. peers you've managed, where did they rank, and what kept them from a 10?").

## Output Format

Deliver a complete scorecard matching `templates/output-template.md`:
1. Role Mission & Compliance Note
2. Measurable 12-Month Outcomes (>=5)
3. Weighted Competency Rubric (1–5 Anchors)
4. Non-Redundant Interview Loop & Bar-Raiser Rules
5. Topgrading / TORC Reference Triangulation Script
6. Quality Check

## Quality Check

- [ ] Role Mission states stage, ARR context, and core inflection
- [ ] At least 5 measurable 12-month outcomes include numeric targets and deadlines
- [ ] Weighted competency rubric sums to 100% and defines 1 / 3 / 5 behavioral anchors
- [ ] Interview loop assigns distinct, non-overlapping focus areas across >=4 interviewers
- [ ] Reference script includes TORC framing + manager/peer/report triangulation and HR compliance note

## Common Pitfalls

1. **Hiring for "big company pedigree" instead of stage-fit outcomes.** A VP who managed a $200M team often stalls when asked to build from $10M to $25M. *Fix:* Anchor Outcomes #1–#3 in the exact build-vs-scale motion required over the next 12 months.
2. **Letting all 5 interviewers ask "walk me through your background."** Unstructured loops waste 4 hours and test charisma five times. *Fix:* Lock distinct competency assignments per interviewer in the loop matrix.
3. **Accepting cherry-picked peer references without former bosses.** Finalists hide underperformance behind friendly peers. *Fix:* Require >=2 direct former managers via TORC.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Who Scorecards, Topgrading chronological/TORC checks, and Google re:Work structured rubrics
- `templates/output-template.md` — Executive hiring scorecard template with outcomes, rubric, interview matrix, and reference script
- `scripts/check-output.py` — Executable validator enforcing Role Mission, >=5 numeric outcomes, 100%-weighted rubric, non-redundant interview matrix, reference script, and HR compliance note

## Related Skills

- **gtm-recruiting**: Sourcing funnels and pipeline management for GTM roles
- **gtm-role-descriptions**: Job descriptions and role scoping for broader GTM teams
- **executive-compensation**: OTE, equity, and ramp packages for VP/C-suite hires
- **team-management**: Post-hire onboarding, 1:1s, and performance management
- **employment-compliance**: Legal and HR guardrails across hiring and employment
