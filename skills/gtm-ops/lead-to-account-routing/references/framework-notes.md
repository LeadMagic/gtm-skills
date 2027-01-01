# Lead-to-Account Routing — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented RevOps, LeanData, and Chili Piper routing methodologies. Authors and vendors are cited for educational reference only and do not imply endorsement.

## 1. Matt Fisher / LeanData — Lead-to-Account Matching & Routing Graphs

**Core Premise:** Traditional CRM lead objects are blind to existing Accounts. A deterministic L2A matching waterfall links every inbound lead to its true corporate parent before ownership logic runs.

| Tier | Match Signal | Confidence | Tie-Breaker Rule |
|---|---|---|---|
| **Tier 1: Exact Domain** | `Lead.Email_Domain` == `Account.Root_Domain` | High | Open Opp > Customer > Latest Activity |
| **Tier 2: Parent-Child** | `Enriched_Ultimate_Parent_ID` or Domain Alias Table | High | Route to Parent Account Owner unless Subsidiary has dedicated AE |
| **Tier 3: Fuzzy Name + Geo** | Stripped Company Name + Country/State + Phone | Medium | Require >=85% token similarity + Country match; else manual review queue |
| **Tier 4: Free Email Fallback** | `gmail.com` / `yahoo.com` + Form Company Name | Low | Match only on exact Phone or Enriched Work Domain; otherwise create net-new Lead |

## 2. Alina Vandenberghe / Chili Piper — Speed-to-Lead & Fair Distribution

**Core Premise:** Routing fairness and conversion velocity require three runtime safeguards:
1. **Calendar-Aware Round-Robin:** Exclude reps with OOO calendar blocks or `Rotation_Paused = true` in real time.
2. **Weighted Calibration:** Assign `1.0` to fully ramped AEs, `0.5` to ramping AEs (months 1–2), and `0.0` to departing reps.
3. **SLA Auto-Reassignment:** If a Tier-1 inbound lead is not touched (call/email/meeting booked) within the SLA clock (e.g., 15–30 minutes), automatically reassign to the next available rep and log an SLA breach.

## 3. Jeff Ignacio — Territory & Routing Governance

**Core Premise:** Every routing graph must resolve conflicts through an explicit **Precedence Stack** and ship with a **QA Test Matrix**:
1. Active Opportunity / Open Renewal
2. Named / Strategic Account
3. Segment × Geography Territory
4. Weighted Round-Robin Pool
5. Catch-All / RevOps Exception Queue (never silently unassigned)

## 4. Worked Hypothetical Example: Enterprise SaaS L2A Spec

**Scenario:** Northstar Data (60 AEs across SMB, Mid-Market, Enterprise) routes 1,800 inbound leads/month in Salesforce + LeanData.
- **Matching Waterfall:** Exact domain catches 74% of leads; Ultimate-Parent D-U-N-S catches 11% (subsidiaries); Fuzzy Name+Geo catches 6%; 9% net-new.
- **SLA Clocks:** Demo Requests (`Tier 1`) alert at `10 min`, auto-reassign at `20 min`, escalate to Manager at `45 min`. Content downloads (`Tier 2`) alert at `4 hours`, reassign at `24 hours`.
- **Capacity Cap:** Max `10` active untouched leads per SDR/AE; overflow routes to regional backup pod.
