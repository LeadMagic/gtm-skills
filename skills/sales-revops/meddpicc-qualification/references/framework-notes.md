# MEDDPICC Qualification — Framework Notes

## 1. Evidence Standard (Whyte & McMahon)

Rep assertions ("they loved the demo", "Sarah is our champion") fail stage-exit inspection. Every `Confirmed` rating on a MEDDPICC dimension requires **observable buyer evidence**:
- **Verbatim quote + source + date:** e.g., `"We lose ~$180K/quarter in manual reconciliation" — VP Finance, Discovery Call 2026-10-14`
- **Documented artifact:** e.g., `RFP Section 4.2 security checklist`, `Redlined MSA returned 2026-11-02`
- **Verified action:** e.g., `Champion forwarded business case to CFO and booked 30-min EB review for 2026-11-10`

If the only proof is a rep's summary without a quote, date, or buyer artifact, cap the dimension at `Partial` or `Open`.

## 2. The Champion Test (Napoli & Dunkel)

A true Champion meets **all three** criteria:
1. **Power & Influence:** Has credibility with the Economic Buyer and Decision Committee.
2. **Personal Win:** Gains measurable career, operational, or political upside if this project succeeds.
3. **Willingness to Sell Internally:** Proactively shares inside intelligence (competing priorities, EB objections, procurement bottlenecks) and takes concrete actions when you are not in the room.

**Test prompt:** Ask the Champion to share the draft business case with the EB or introduce you to InfoSec before the next call. If they refuse or stall, downgrade Champion to `Partial` (Coach).

## 3. Stage-Exit Gate Matrix

| Target Stage | Mandatory `Confirmed` Dimensions | Allowed `Partial` / `Open` |
|---|---|---|
| Discovery -> Solution | Identify Pain, Champion (initial) | Metrics (`Open` flagged), EB, Paper Process |
| Solution -> Proposal | Identify Pain, Metrics (baseline+target), Decision Criteria, Champion (tested) | EB (engaged/scheduled), Paper Process (scoped) |
| Proposal -> Negotiation | All above + Economic Buyer engaged + Decision Process (dated) | Paper Process (in-flight with dates) |
| Negotiation -> Commit | All 8 dimensions `Confirmed` with dated Paper Process | None |

## 4. Worked Hypothetical Example Excerpt

*Note: The figures and company below are a hypothetical example for illustration.*

- **Deal:** Acme Logistics (hypothetical) — $120,000 ACV, Stage: Proposal -> Negotiation
- **Metrics (`Confirmed`):** Baseline: 42 hrs/week manual EDI reconciliation; Target: <8 hrs/week (~$140K/yr labor savings). Evidence: `"42 hours every week across three analysts" — Dir. RevOps, Call 2026-10-08`.
- **Economic Buyer (`Confirmed`):** Elena Vance, CFO. Evidence: Attended 2026-10-22 executive alignment call; confirmed Q4 budget line item.
- **Champion (`Confirmed`):** Marcus Chen, VP Operations (distinct from CFO). Evidence: Built internal ROI deck and co-presented to CFO on 2026-10-22.
- **Decision Process (`Confirmed`):** Tech sign-off 2026-11-05 (IT Lead), CFO commercial approval 2026-11-12.
- **Paper Process (`Confirmed`):** Security questionnaire submitted 2026-10-25 (InfoSec Lead), MSA redlines due 2026-11-14 (Legal Counsel), PO issuance 2026-11-20 (Procurement).
- **Verdict:** **ADVANCE** — all Proposal->Negotiation gates backed by dated buyer evidence.
