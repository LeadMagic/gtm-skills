# Post-Call Follow-Through — Framework & Operational Standards

## 1. Call Outcome Classification Rubric

| Outcome | Definition | Mandatory Evidence | Required Next Action |
| :--- | :--- | :--- | :--- |
| **Advance** | Next milestone scheduled or buyer exit criteria explicitly satisfied | Calendar invite confirmed or buyer named date/time + attendees | Send recap within 2 hours; lock agenda 24h prior |
| **Hold / Pending** | Buyer agreed to internal review/approval with a target date | Named internal reviewer + ISO target date (`YYYY-MM-DD`) | Log commitment in ledger; set T-1d reminder |
| **Stalled / Risk** | Vague next step, missing Economic Buyer, or unresolved blocker | "Circle back next month", budget freeze, or no named owner | Trigger 2-week unblock maneuver or escalate to manager |
| **Disqualified** | Explicit no-fit, competitor lock-in, or canceled initiative | Verbatim buyer statement of disqualification | Log Closed-Lost reason in CRM diff; archive commitments |

## 2. Recap Email Guardrails (Gong & Sandler Benchmarks)

- **Send Window**: Within 4 business hours of call end (2 hours for enterprise/executive calls).
- **Word Count Target**: 120–220 words. Longer recaps reduce executive read-through and bury the ask.
- **Voice & Tone**: Match the sender's spoken cadence. Avoid filler openers ("Hope this email finds you well", "Thank you so much for your time today", "As per our conversation").
- **Decision vs. Question Separation**: Never present a seller assumption as a buyer decision. If the buyer did not confirm a timeline or requirement, place it in **Open Questions**.
- **Action Item Contract**: Every action item MUST contain four fields:
  1. `Owner` (named person, never "Team" or "TBD")
  2. `Owner Side` (`Buyer` or `Seller`)
  3. `Due Date` (`YYYY-MM-DD` ISO format)
  4. `Transcript Evidence` (`[MM:SS]` timestamp or verbatim quote snippet)

## 3. Reviewable CRM Field Diff Rules (SPICED Standard)

Automated transcript tools frequently corrupt CRM records by overwriting rep-verified fields with noisy LLM guesses. Enforce these diff actions:

| Action | When to Use | Guardrail |
| :--- | :--- | :--- |
| `Add` | Current CRM field is blank and transcript provides explicit evidence | Must cite `[MM:SS]` or verbatim quote |
| `Update` | Transcript contradicts or refines current CRM value | Show `Current` -> `Proposed` side-by-side; require rep sign-off |
| `Confirm` | Transcript validates existing CRM value | Record confirmation date and quote |
| `Flag Conflict` | Buyer statement conflicts with another stakeholder or CRM record | Do NOT propose overwrite; escalate for manual reconciliation |

## 4. Cross-Call Commitment Ledger & Promise-Keeping SLA

Commitments are tracked in `assets/commitment-ledger.csv` with schema:
`commitment_id,account,owner,owner_side,action,due_date,status,source_call_date`

### SLA & Aging Thresholds
- **Seller Promise-Keeping SLA Target**: >= 95% of seller commitments completed on or before `due_date`.
- **Buyer Follow-Through Health**: < 70% buyer completion rate across 2+ calls indicates champion weakness or low urgency.
- **Aging Buckets** (evaluated against `--as-of YYYY-MM-DD`):
  - `Overdue`: `status` in (`open`, `in_progress`) and `due_date < as_of`.
  - `Due Soon (<=3d)`: `status` in (`open`, `in_progress`) and `0 <= (due_date - as_of) <= 3 days`.
  - `Missing Owner`: `owner` is blank, `TBD`, or `unassigned`.
  - `Completed`: `status == completed` (or `done`).

## 5. Internal Handoff Standards

Internal handoff notes must never be copy-pasted into the buyer recap. Include:
1. **Political & Stakeholder Map**: Who championed, who stayed silent, who raised unaddressed skepticism.
2. **Technical / Security Prerequisites**: Environment constraints, SSO/SCIM requirements, data residency, or sandbox needs.
3. **Commercial & Procurement Signals**: Fiscal year-end, budget cycle, legal redlines mentioned offhand.
4. **Next-Call Objective**: Single measurable outcome required on the next touchpoint.
