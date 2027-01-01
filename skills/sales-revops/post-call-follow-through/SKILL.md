---
name: post-call-follow-through
description: >-
  Use after any discovery, demo, executive, or CS call when turning a pasted or
  exported transcript into a verified buyer-facing recap email, reviewable CRM
  field diff, cross-call commitment ledger, and internal handoff notes. Works
  on raw transcripts with zero tool lock-in. Triggers on: "post-call follow-up",
  "call recap", "CRM diff", "commitment ledger", "transcript follow-through".
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: sales-revops
  tags: [post-call, follow-up, transcript, crm-diff, commitments, handoff, revops]
  related_skills: [meddpicc-qualification, mutual-action-plans, meeting-prep, crm-data-hygiene]
  frameworks:
    - "Sandler Selling System — Up-Front Contracts & Post-Call Debrief"
    - "Winning by Design — SPICED Call-to-CRM Evidence Standard"
    - "Gong Revenue Intelligence — High-Converting Recap & Next-Step Benchmarks"
---

# Post-Call Follow-Through

## Overview

Deals rarely stall because a call went poorly; they stall in the 48 hours after the call when recap emails arrive late, action items lack owners or dates, CRM fields are overwritten silently without evidence, and verbal commitments slip across calls.

This skill converts any pasted or exported call transcript (Zoom, Gong, Meet, Teams, or plain notes) into a five-part execution package with zero tool lock-in: outcome classification, a buyer-facing recap email in the sender's voice, a reviewable CRM field diff, an updated cross-call commitment ledger, and internal handoff notes.

## When to Use

- User pastes or attaches a sales, renewal, or CS call transcript and asks for follow-up
- User wants a buyer-facing recap email with verified decisions and dated action items
- User needs a reviewable CRM field update diff rather than silent CRM overwrites
- User wants to audit open commitments across calls or prepare a Sales-to-CS/SE handoff

Do NOT use for:
- Multi-milestone buyer-seller project plans — use `mutual-action-plans`
- Full MEDDPICC deal scoring across an opportunity — use `meddpicc-qualification`
- Running live discovery questions during a call — use `discovery-call-execution`

## Authoritative Foundations

- **Sandler Selling System — Up-Front Contracts & Post-Call Debrief.** Every next step requires a clear mutual purpose, owner, and calendar date; unverified assumptions are flagged as open questions rather than stated as agreed facts.
- **Winning by Design — SPICED Call-to-CRM Evidence Standard.** CRM updates must cite verbatim transcript evidence or timestamped quotes before changing stage, pain, impact, or close-date fields.
- **Gong Revenue Intelligence — Recap & Next-Step Benchmarks.** High-converting recaps stay concise (<220 words), mirror the buyer's exact language, separate agreed decisions from open questions, and anchor every action item to an owner and ISO date.

## Step-by-Step Process

### Phase 1: Classify Call Outcome & Extract Evidence

1. Identify call metadata: account, attendees (buyer vs. seller), call type (`Discovery`, `Demo`, `Executive Alignment`, `Security/Procurement`, `QBR`), and call date (`YYYY-MM-DD`).
2. Classify the call outcome:
   - **Advance**: Concrete next meeting booked or mutual exit criteria met.
   - **Hold / Pending**: Buyer committed to internal review with a specific date, no meeting yet.
   - **Stalled / Risk**: Vague "we'll circle back", missing Economic Buyer, or unaddressed objection.
   - **Disqualified / Closed-Lost**: Explicit no-fit or budget freeze confirmed.
3. Extract only **verified facts** anchored to transcript evidence (`[MM:SS]` or quote snippet). Never fabricate metrics, timelines, or approvals not spoken on the call.

### Phase 2: Draft Buyer-Facing Recap Email

Draft the email using `templates/recap-email-template.md` in the sender's natural voice:
- **Opening**: 1–2 sentences thanking attendees and referencing the core business priority in the buyer's words.
- **Verified Decisions**: Bullet list of what both sides explicitly agreed on.
- **Action Items**: Table or bullets where **every** item has `[Owner]`, `[YYYY-MM-DD]`, and `[Transcript Evidence]`.
- **Open Questions**: Unresolved items requiring async answer before the next call.
- Keep under 220 words; zero AI-slop openers ("hope this finds you well", "per our conversation").

### Phase 3: Build Reviewable CRM Field Diff (Never Silent Overwrite)

Produce a structured diff table comparing `Current CRM Value` -> `Proposed Value`, `Change Action` (`Add`, `Update`, `Confirm`, `Flag Conflict`), and `Transcript Evidence`. Never overwrite a populated CRM field without showing the prior value and verbatim proof.

### Phase 4: Update Cross-Call Commitment Ledger & Aging Sweep

Log every buyer and seller commitment into `assets/commitment-ledger.csv` schema (`commitment_id`, `account`, `owner`, `owner_side`, `action`, `due_date`, `status`, `source_call_date`). Run `scripts/commitment-ledger.py` to flag overdue items, items due within 3 days, missing owners, and compute the promise-keeping SLA rate.

### Phase 5: Write Internal Handoff & Coaching Notes

Summarize internal-only context excluded from the buyer email: stakeholder politics, unspoken risks, SE/CS onboarding prerequisites, and next-call objective.

## Output Format

Deliver a structured markdown package matching `templates/output-template.md`:
1. Call Metadata & Outcome Classification
2. Buyer-Facing Recap Email
3. Reviewable CRM Field Diff
4. Action Items & Commitment Ledger Update
5. Internal Handoff & Risk Notes
6. Quality Check

## Quality Check

- [ ] Call outcome classified (`Advance`, `Hold`, `Stalled`, or `Disqualified`) with evidence
- [ ] Buyer recap email uses sender voice, <220 words, and separates decisions from open questions
- [ ] Every action item has an explicit owner, ISO `YYYY-MM-DD` due date, and transcript evidence reference
- [ ] CRM field diff shows Current vs. Proposed values with verbatim evidence (zero silent overwrites)
- [ ] Internal handoff notes capture risks and stakeholder dynamics excluded from the buyer email

## Common Pitfalls

1. **Turning polite buyer nods into "agreed decisions".** *Fix:* Only list a decision if the buyer explicitly confirmed it in the transcript; otherwise place it under Open Questions.
2. **Dateless action items ("Follow up next week").** *Fix:* Convert every relative phrase into an explicit `YYYY-MM-DD` date and named owner.
3. **Auto-sending follow-up emails or silently mutating CRM.** *Fix:* Always route through a reviewable diff and draft queue (`assets/n8n-transcript-to-draft-followup.json`).

## Execution Artifacts

- `references/framework-notes.md` — Outcome classification rubric, commitment SLA thresholds, and CRM diff rules
- `templates/output-template.md` — Full post-call execution deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `templates/recap-email-template.md` — Standalone buyer-facing recap email template
- `scripts/commitment-ledger.py` — Offline CSV aging & promise-keeping SLA analyzer (`--as-of YYYY-MM-DD`, `--json`)
- `assets/commitment-ledger.csv` — Sample cross-call commitment ledger
- `assets/n8n-transcript-to-draft-followup.json` — Draft-only n8n workflow (writes to review queue, never auto-sends)
- `scripts/fixtures/fail-ai-slop-opener.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-crm-diff.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-owner-date.md` — Supporting execution artifact
- `scripts/fixtures/fail-no-evidence.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **meddpicc-qualification**: Score full deal qualification from call evidence
- **mutual-action-plans**: Turn post-call milestones into a shared buyer-seller timeline
- **crm-data-hygiene**: Field survivorship and governance rules for CRM writes
