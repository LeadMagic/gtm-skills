# HubSpot Setup — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of HubSpot Knowledge Base Lifecycle Stages, HubSpot Academy CRM Setup, and Winning by Design Revenue Architecture.

## 1. HubSpot Lifecycle Stage Progression Rules

HubSpot's `Lifecycle Stage` property is designed to move **forward only** (`Subscriber -> Lead -> MQL -> SQL -> Opportunity -> Customer -> Evangelist`). Moving stages backward breaks funnel conversion timestamps (`Date entered [Stage]`):

| Lifecycle Stage | Entry Trigger | SLA / Owner | Exit / Disqualification Rule |
|---|---|---|---|
| **Lead** | Contact created via import, form, or enrichment | Marketing Ops (automated) | Validated against ICP & suppression list |
| **MQL** | High-intent hand-raise (Demo/Pricing) OR ICP + intent threshold | SDR (`<= 5 min` speed-to-lead) | Disqualified -> `Lead Status = Unqualified` (keep Lifecycle intact or use `Other`) |
| **SQL** | Discovery call booked & ICP/Pain confirmed | AE (`24h` acceptance SLA) | Accepted -> creates associated **Deal** |
| **Opportunity** | Open Deal in Pipeline (`Amount > $0`) | AE | Closed-Won -> `Customer`; Closed-Lost -> `Lead Status = Nurture` |

**Anti-Pattern:** Allowing workflows to overwrite `Lifecycle Stage` backward when a customer downloads a blog PDF. Always gate HubSpot workflows with *"Only set if current stage is earlier"* (or enable HubSpot's native forward-only lifecycle sync).

## 2. Pipeline & Required Property Gates

Keep HubSpot Sales Pipelines lean (`5–7` active stages max). Configure **required properties** on stage transitions:
- Entering `Qualified to Buy`: `Deal Amount`, `Close Date`, `Primary Pain (SPICED)`.
- Entering `Decision Maker Bought-In`: `Economic Buyer Contact` associated, `Next Step Date`.
- Entering `Closed Lost`: `Closed Lost Reason` (controlled dropdown—never free-text only) + `Competitor` (if applicable).

## 3. Marketing Contacts vs. Non-Marketing Contacts Billing Guardrail

Set explicit workflows to mark bounced, unsubscribed, and disqualified contacts as **Non-Marketing Contacts** monthly so HubSpot tier overages do not spike SaaS spend.
