# Solutions Engineering POV — Framework Notes

## 1. John Care's POV Governance Rules

From *Mastering Technical Sales*:
- **No criteria, no sandbox:** A POV without written pass/fail criteria is unpaid consulting.
- **Earn the right to run a POV:** Confirm pain and Economic Buyer sponsorship first; otherwise a technical win still ends in "no decision."
- **Exit gate = Technical Win:** At the Decision Meeting, explicitly ask the Buyer Technical Owner to confirm: *"Based on the agreed criteria, do we have your technical recommendation?"*

## 2. Peter Cohan's Proof Sequencing

In *Great Demo!*, lead with the final business deliverable ("Do the Last Thing First") rather than setup mechanics. Structure each POV test case around the output screenshot or metric the executive buyer cares about, then walk backward into how the workflow produced it.

## 3. Worked Hypothetical POV Charter Excerpt

*Note: All company names, dates, and metrics below are hypothetical examples.*

- **Account:** Meridian Health Systems (hypothetical)
- **Dates:** Start `2026-11-02` | End `2026-11-20` | Decision Meeting `2026-11-19`
- **Owners:** Buyer Technical Owner: `Priya Nair (Principal Data Architect)` | Seller SE Owner: `Devon Brooks (Senior SE)`
- **Explicit Non-Goals:** (1) No EHR HL7 real-time writeback during POV; (2) No production PHI ingestion (synthetic FHIR bundle only).
- **Success Criterion SC1:**
  - Baseline: `14 hours` nightly batch ETL latency
  - Target Threshold: `<= 15 minutes` end-to-end sync
  - Measurement Method: `Timestamp delta log across 10,000 synthetic records`
  - Pass/Fail Rule: `PASS if P95 latency <= 15 min across 3 consecutive runs; FAIL otherwise`
- **Weighted Decision Matrix:** Latency (`40%`, `TC1`), RBAC & Audit Logs (`35%`, `TC2`), Admin Effort (`25%`, `TC3`).
