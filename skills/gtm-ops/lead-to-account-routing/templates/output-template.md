# Lead-to-Account Routing Specification: [Company Name]

**Owner (DRI):** [Name, Role]
**CRM & Routing Stack:** [e.g., Salesforce + LeanData / Chili Piper / HubSpot]
**Effective Date:** [YYYY-MM-DD]

## Routing Scope & System Stack

- **Inbound Channels Covered:** [Demo requests, pricing page, content downloads, partner referrals]
- **Routing Engine:** [Tool & fallback automation]
- **Fallback / Exception Queue:** [Named queue + RevOps alert channel]

## Lead-to-Account Matching Waterfall & Tie-Breakers

| Tier | Match Logic | Exclusion / Guardrail | Tie-Breaker Rule |
|---|---|---|---|
| Tier 1: Exact Domain | [Normalized email domain == Account domain] | [Exclude free ISPs: gmail, yahoo, etc.] | [Open Opp > Customer > Most Recent] |
| Tier 2: Parent-Child | [Ultimate parent ID / subsidiary alias] | [Check regional carve exceptions] | [Parent Owner unless local AE assigned] |
| Tier 3: Fuzzy Match | [Normalized name + Country/State + Phone] | [Threshold >= 85% + Geo match] | [Highest ARR / Employee count] |
| Tier 4: Net-New / Free Email | [No match found or personal email] | [Route to SDR qualification] | [Create net-new Lead] |

## Ownership Assignment Precedence Table

| Priority | Rule Name | Criteria | Target Owner / Pool | Override Conditions |
|---|---|---|---|---|
| 1 | [Open Opportunity] | [Matched Account has open Opp] | [Opportunity Owner] | [None] |
| 2 | [Named / Strategic] | [Account on Named list] | [Assigned Strategic AE] | [None] |
| 3 | [Segment x Geo] | [Employee band + Country/State] | [Regional Pod Pool] | [Exclude OOO] |
| 4 | [Weighted Round-Robin] | [Remaining qualified leads] | [Active AE/SDR Pool (1.0 / 0.5)] | [Skip if at cap] |

## OOO, Capacity Caps & SLA Escalation Timers

- **OOO Exclusion Mechanism:** [Calendar sync / CRM `Active_in_Rotation` flag]
- **Capacity Cap:** [Max X untouched leads per day/week per rep]
- **SLA Reassignment & Escalation Timers:**

| Lead Tier | Initial Alert | Auto-Reassign Trigger | Manager Escalation | Logged Metric |
|---|---|---|---|---|
| Tier 1 (Demo / High Intent) | [X min] | [Y min untouched → next rep] | [Z min → Manager Slack] | [Speed-to-Lead %] |
| Tier 2 (Content / Low Intent) | [X hours] | [Y hours untouched → pool] | [Z hours → RevOps audit] | [24h Touch %] |

## Routing QA Test Matrix

| Test ID | Scenario | Input Lead Signals | Expected Matched Account | Expected Owner / Action | Expected SLA |
|---|---|---|---|---|---|
| QA-01 | [Exact domain match] | [Signal] | [Account] | [Owner] | [SLA] |
| QA-02 | [Parent-child subsidiary] | [Signal] | [Parent/Sub Account] | [Owner] | [SLA] |
| QA-03 | [Fuzzy name + geo] | [Signal] | [Account] | [Owner] | [SLA] |
| QA-04 | [OOO / capacity cap hit] | [Signal] | [Account] | [Next eligible rep] | [SLA] |
| QA-05 | [SLA timeout breach] | [Signal] | [Account] | [Auto-reassigned rep] | [SLA] |

## Quality Check

- [ ] Matching waterfall covers exact domain, parent-child subsidiary, fuzzy rules, and tie-breakers
- [ ] Assignment precedence table orders Open Opp, Named, Territory, and Round-Robin without ambiguity
- [ ] OOO exclusion, capacity caps, and SLA auto-reassignment timers have numeric thresholds
- [ ] QA test matrix includes >=5 scenarios with expected owner and SLA outcomes
