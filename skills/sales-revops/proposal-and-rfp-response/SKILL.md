---
name: proposal-and-rfp-response
description: >-
  Use when building a champion-forwardable B2B proposal, Statement of Work
  (SOW), or RFP response. Enforces a discovery-readiness gate before quoting,
  reconciles commercial line-item math, defines explicit SOW non-goals and
  acceptance criteria, and scores RFP bid/no-bid fit.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: sales-revops
  tags: [proposal, rfp, sow, pricing, bid-no-bid, deal-execution, revops]
  related_skills: [deal-desk, meddpicc-qualification, mutual-action-plans, post-call-follow-through]
  frameworks:
    - "APMP — Capture & Proposal Management Bid/No-Bid Standard"
    - "Chris Orlob (pclub.io) — Champion-Forwardable Executive Summary"
    - "MEDDPICC — Discovery Readiness & Paper Process Gate"
---

# Proposal & RFP Response

## Overview

Sending a 20-page generic proposal before verifying quantified pain, the Economic Buyer, and decision criteria trains buyers to skip straight to the price page and ghost. Similarly, responding to every blind RFP burns SE and AE capacity on unwinnable column-fodder bids.

This skill enforces a strict **Discovery-Readiness Gate** (refusing premature proposals in favor of a Discovery Gap List), structures a **champion-forwardable proposal** written in the buyer's exact words, locks **SOW scope, non-goals, and acceptance criteria**, scores **RFP bid/no-bid** feasibility, and reconciles commercial math to the cent.

## When to Use

- User asks to draft a customer proposal, executive summary, or Statement of Work (SOW)
- User receives an RFP/RFI and needs a bid/no-bid decision and requirement compliance matrix
- User needs commercial line-item pricing reconciled (`qty * unit_price * (1 - discount)` vs. stated TCV)

Do NOT use for:
- Internal margin modeling, discount approvals, or procurement redlines — use `deal-desk`
- Full opportunity qualification scoring — use `meddpicc-qualification`
- Post-call recap emails and CRM diffs — use `post-call-follow-through`

## Authoritative Foundations

- **APMP — Bid/No-Bid & Compliance Matrix Standard.** Requires weighted qualification (100% weight sum) and explicit requirement status (`Compliant`, `Partial`, `Roadmap`, `Non-Compliant`) before committing proposal resources.
- **Chris Orlob — Champion-Forwardable Proposal Architecture.** Leads with the buyer's quantified business problem, current-state cost of inaction, and measurable target outcome in the buyer's own language before showing price.
- **MEDDPICC Discovery-Readiness Gate.** Blocks blind quoting when Quantified Pain, Economic Buyer, or Decision Criteria are unverified.

## Step-by-Step Process

### Phase 1: Run the Discovery-Readiness Gate

Check three prerequisites from deal notes or transcripts:
1. **Quantified Pain / Cost of Inaction** (metric + baseline + financial/operational impact)
2. **Economic Buyer** (named person with budget authority, not just a technical evaluator)
3. **Decision Criteria & Process** (how the buyer evaluates and approves)

If **any** prerequisite is unverified, **stop proposal drafting** and output a **Discovery Gap List** with specific questions for the next buyer call.

### Phase 2: Run RFP Bid/No-Bid Scorecard (RFP Track)

Evaluate `assets/rfp-bid-no-bid-scorecard.csv` across weighted criteria (weights must sum to `100%`): Strategic Fit, Relationship/Incumbent Access, Technical Compliance, Delivery Capacity, and Commercial Margin.
- `>= 75`: **BID**
- `55–74`: **CONDITIONAL BID** (requires executive sponsor sign-off)
- `< 55`: **NO-BID** (send polite decline + offer alternative)

### Phase 3: Draft Champion-Forwardable Executive Summary & SOW

Use `templates/proposal-sow-template.md`:
- Mirror the buyer's exact terminology for pain and desired outcomes.
- Define **In-Scope Deliverables**, **Explicit Non-Goals** (what is excluded to prevent scope creep), and **Acceptance Criteria** (objective test for completion).

### Phase 4: Build Compliance Matrix & Reconcile Commercial Math

1. Map every RFP requirement into `assets/rfp-compliance-matrix.csv` with owner and evidence.
2. Reconcile all commercial line items with `scripts/proposal-rfp-math-check.py` so `qty * unit_price * (1 - discount_pct/100) * (term_months/12 or unit)` equals `line_total` and the sum equals stated `TCV`.

## Output Format

Deliver a structured markdown document matching `templates/output-template.md`:
1. Discovery-Readiness Gate (Pass or Discovery Gap List)
2. RFP Bid/No-Bid Scorecard (if RFP)
3. Champion-Forwardable Executive Summary
4. SOW Scope, Non-Goals & Acceptance Criteria
5. Commercial Line Items & Reconciled TCV
6. Requirement Compliance Matrix
7. Quality Check

## Quality Check

- [ ] Discovery-Readiness Gate verified (Quantified Pain, Economic Buyer, Decision Criteria) or Discovery Gap List issued
- [ ] RFP Bid/No-Bid weights sum to 100% with clear BID / CONDITIONAL / NO-BID verdict
- [ ] SOW includes explicit **Non-Goals** and measurable **Acceptance Criteria**
- [ ] Commercial line-item math reconciles cleanly to stated TCV (`scripts/proposal-rfp-math-check.py`)
- [ ] Compliance matrix tags every requirement without vague "Yes" hand-waving

## Common Pitfalls

1. **Sending a quote after a single feature demo.** *Fix:* Enforce the Discovery-Readiness Gate; issue a Discovery Gap List first.
2. **Omitting SOW Non-Goals.** *Fix:* List 3+ explicit exclusions so implementation does not absorb free custom work.
3. **Discount or term math errors in commercial tables.** *Fix:* Run `scripts/proposal-rfp-math-check.py` before export.

## Execution Artifacts

- `references/framework-notes.md` — Discovery gate rubric, APMP bid/no-bid thresholds, and SOW acceptance rules
- `templates/output-template.md` — Full proposal & RFP response deliverable template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `templates/proposal-sow-template.md` — Standalone champion-forwardable proposal + SOW template
- `scripts/proposal-rfp-math-check.py` — Commercial quote TCV & RFP scorecard weight validator
- `assets/rfp-bid-no-bid-scorecard.csv` — Weighted RFP qualification scorecard
- `assets/rfp-compliance-matrix.csv` — Requirement compliance tracking matrix
- `scripts/fixtures/fail-line-math.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-compliance.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-nongoals.md` — Supporting execution artifact
- `scripts/fixtures/fail-tcv-mismatch.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **deal-desk**: Margin modeling, discount tiers, and procurement redlines
- **meddpicc-qualification**: Transcript-backed deal qualification
- **mutual-action-plans**: Shared buyer-seller close and implementation plan
