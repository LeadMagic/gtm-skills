# Tool Selection & Stack Builder — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Jen Igartua's stack layering, Jesse Ouellette's lean stack principles, Eric Nowoslawski's agency stack, and HubSpot Academy CRM automation standards.

## 1. Stack Layering by ARR Stage (Lean Stack Rule)

Adding enterprise tools before product-market fit creates integration debt and unused shelfware. Match stack complexity strictly to ARR stage:

| ARR Stage | CRM | Enrichment & List | Outbound / Sequencing | Target Tool Spend Ceiling |
|---|---|---|---|---|
| **Pre-PMF / `<$1M ARR`** | Attio or HubSpot Starter | LeadMagic + manual LinkedIn | 1 sequencer (Instantly/Smartlead) | `< $500/mo` |
| **Seed–Series A (`$1M–$5M`)** | HubSpot Pro or Attio | Clay + LeadMagic waterfall | Sequencer + lightweight n8n | `1.5% – 2.5%` of ARR |
| **Series B+ (`$5M–$25M+`)** | Salesforce or HubSpot Ent. | Clay + Warehouse + API enrichment | Enterprise SEP (Outreach/Salesloft) + RevOps | `2.0% – 3.5%` of ARR |

## 2. Jen Igartua — 4-Question Tool Evaluation Gate

Before approving any new GTM SaaS purchase, require written answers to four gates:
1. **Process First:** Is the manual workflow already proven and documented? (Never buy software to invent a missing process.)
2. **System of Record:** Which existing tool is the canonical source of truth, and does the new tool integrate natively without brittle Zapier glue?
3. **Adoption Owner:** Who owns admin, QA, and enablement (`>= 4 hrs/week` capacity)?
4. **90-Day Sunset Criterion:** What measurable metric (hours saved, reply lift, data coverage) triggers cancellation at Day 90 if missed?

## 3. Anti-Patterns (Shelfware Prevention)

- **Two Tools Doing One Job:** Never run overlapping data vendors without a documented waterfall hierarchy.
- **Unconnected Point Solutions:** Any tool that cannot sync outcomes back to CRM fails attribution and should be cut at renewal.

## Operational Audit & Execution Checklist (`tool-selection-stack`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Jen Igartua (Go Nimbly) — Stack layering** — Layer the stack as must-have basics, performance boosters, and delighters; don't buy boosters before basics work.; **Jesse Ouellette — Lean stack** — Start with the fewest tools that run the process, and add a tool only when a stable process is bottlenecked.; **Eric Nowoslawski — Agency stack** — Cold email infra at scale — 2 inboxes/domain, backup inboxes, Creative Ideas testing.) and hands off cleanly to `revops-tech-stack, gtm-tool-cost-model, gtm-spend-management, solo-founder-gtm, clay-automation` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
