---
name: executive-operating-cadence
description: >-
  Use when designing an internal GTM executive operating rhythm across WBR,
  MBR, and internal QBRs. Produces timeboxed meeting agendas, a 6-page/2-page
  narrative pre-read memo spec, red/amber metric exception protocol, and a
  written decision/action-owner log.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: management-leadership
  tags: [operating-cadence, wbr, mbr, qbr, executive-meetings, narrative-memo, decision-log]
  related_skills: [gtm-leadership, product-operations, annual-gtm-okr-planning, board-meeting-prep, pipeline-management]
  frameworks:
    - "Colin Bryar & Bill Carr — Working Backwards (Amazon WBR & 6-Page Narrative Memos)"
    - "Andy Grove — High Output Management (Operational Reviews & Leading Indicators)"
    - "Matt Mochary — The Great CEO Within (Meeting Architecture & Issue-Resolution Logs)"
---

# Executive Operating Cadence

## Overview

Executive teams rarely fail from a lack of meetings—they fail from status-theater meetings where functional VPs read slide decks aloud, skip hard trade-offs, and leave without written owners or deadlines. Worse, lagging metrics (closed-won ARR) get reviewed too late to fix leading-indicator breaks (pipeline creation, activation, SDR connect rates).

This skill builds a crisp internal GTM executive operating rhythm (distinct from customer-facing QBRs): a Weekly Business Review (WBR), Monthly Business Review (MBR), and internal GTM QBR calendar with strict timeboxes, a silent narrative pre-read memo template, a Red/Amber metric exception root-cause protocol, and a central Decision & Action-Owner Log.

## When to Use

- Standing up or overhauling WBR, MBR, and internal GTM QBR rhythms
- Replacing slide-deck status updates with Amazon-style narrative pre-reads and silent reading
- Fixing meetings where decisions are re-litigated or action items vanish between weeks
- Connecting leading indicators (pipeline velocity, SDR meetings, onboarding TTFV) to executive escalation

Do NOT use for:
- Customer-facing QBRs or account renewal reviews — use `qbr-planning`
- Annual company-wide OKR target setting — use `annual-gtm-okr-planning`

## Authoritative Foundations

- **Colin Bryar & Bill Carr — *Working Backwards* (Amazon WBR & Narrative Memos).** Separates weekly operational metric inspection (WBR: input/output metrics, anomaly inspection, no slides) from strategic deep dives (MBR/OP1: written 2- to 6-page narrative memos read silently at the start of the meeting).
- **Andy Grove — *High Output Management* (Operational Reviews & Leading Indicators).** Focuses executive attention on leading indicators and exception-based management so leadership intervenes when input trends bend rather than waiting for quarter-end ARR misses.
- **Matt Mochary — *The Great CEO Within* (Meeting Architecture & Issue-Resolution Logs).** Enforces strict meeting timeboxes, pre-read completion gates, and a persistent Decision & Action Log (`Decision`, `Owner`, `Date`, `Review Trigger`).

## Step-by-Step Process

### Phase 1: WBR / MBR / Internal QBR Calendar & Timeboxes
1. **Weekly Business Review (WBR — 45–60 min, Monday):** Inspect automated GTM scorecard (leading + lagging indicators). Discuss *only* Red/Amber exceptions and immediate unblocks. Zero slide decks.
2. **Monthly Business Review (MBR — 90 min, Week 1):** Deep-dive on 1–2 strategic themes (e.g., Enterprise win-rate drop, Paid CAC spike) using a written narrative memo.
3. **Internal GTM QBR (Half-day, Week 12/1):** Score quarterly OKRs, audit unit economics, and lock next-quarter resource shifts.

### Phase 2: Narrative Pre-Read Memo Specification
Replace slide decks with a structured written memo shared 24 hours before MBR/QBR:
- **Silent Read Window:** First 10–15 minutes of the meeting reserved for silent reading and inline comments.
- **Required Sections:** Context & Objective → Current State (Metrics Table) → Root-Cause Diagnosis → Options Considered (with Trade-Offs) → Recommendation & Explicit Decision Prompt.

### Phase 3: Red / Amber Metric Exception Protocol
Define Green / Amber / Red thresholds for core GTM metrics. Any **Red** or **2-week Amber** metric triggers a 4-line exception block before the WBR:
- `Metric & Variance` → `5-Why Root Cause` → `Corrective Action & Single Owner` → `Expected Recovery Date`.

### Phase 4: Written Decision & Action-Owner Log
Maintain a single persistent log with `Decision ID`, `Date`, `Meeting`, `Decision Made`, `Single Owner`, `Next Action Due`, and `Review Trigger` so settled calls are never re-debated without new evidence.

## Output Format

Deliver a complete operating system matching `templates/output-template.md`:
1. GTM Cadence Calendar (WBR, MBR, Internal QBR)
2. Narrative Pre-Read Memo Specification
3. Red / Amber Metric Exception Protocol
4. Decision & Action-Owner Log Schema
5. Quality Check

## Quality Check

- [ ] WBR, MBR, and internal QBR each have explicit cadence, duration/timebox, owner, and agenda
- [ ] Narrative pre-read spec enforces advance distribution, silent reading, and decision prompts
- [ ] Red/Amber exception protocol defines numeric variance thresholds and root-cause fields
- [ ] Decision log includes Decision, Owner, Date, and Review Trigger columns with >=2 sample entries

## Common Pitfalls

1. **Reviewing Green metrics in the WBR.** Spending 35 minutes celebrating what is on track leaves 10 minutes for broken pipeline. *Fix:* Auto-skip Green rows; spend 90% of WBR time on Red/Amber exceptions.
2. **Allowing "verbal updates" when a pre-read is late.** Rewarding unprepared VPs kills the written culture. *Fix:* If the memo is not posted 24h prior, reschedule that agenda item.
3. **Recording meeting notes without a Decision Log.** Prose notes bury commitments. *Fix:* Extract every call into the Decision & Action-Owner table before closing the meeting.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of Working Backwards WBR/memos, Grove leading indicators, and Mochary issue logs
- `templates/output-template.md` — Executive operating cadence template with WBR/MBR/QBR calendar, memo spec, exception table, and decision log
- `scripts/check-output.py` — Executable validator enforcing WBR/MBR/QBR timeboxes, narrative pre-read, Red/Amber exception protocol, and Decision Log schema

## Related Skills

- **gtm-leadership**: Broader executive leadership and war-room governance
- **product-operations**: Product Review rituals and AOR governance
- **annual-gtm-okr-planning**: Annual OKRs tracked inside this operating cadence
- **board-meeting-prep**: Rolling MBR/QBR insights into quarterly board decks
- **pipeline-management**: Deal-level inspection feeding the WBR pipeline scorecard
