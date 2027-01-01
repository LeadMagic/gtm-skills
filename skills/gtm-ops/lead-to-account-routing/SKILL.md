---
name: lead-to-account-routing
description: >-
  Use when designing or fixing enterprise CRM lead-to-account (L2A) matching
  and ownership routing across LeanData, Chili Piper, HubSpot, or Salesforce.
  Produces a matching waterfall, assignment precedence table, OOO/capacity
  caps, SLA escalation timers, and a QA test-case matrix.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: gtm-ops
  tags: [lead-routing, lead-to-account, leandata, chili-piper, territories, revops, sla]
  related_skills: [inbound-triage, gtm-operations, pipeline-management, sla-management, crm-migration-playbook]
  frameworks:
    - "Matt Fisher / LeanData — Lead-to-Account Matching & Routing Graphs"
    - "Alina Vandenberghe / Chili Piper — Speed-to-Lead & Fair Distribution Rules"
    - "Jeff Ignacio — Territory & Routing Governance"
---

# Lead-to-Account Routing

## Overview

In B2B CRMs, unattached leads create split-brain selling: an SDR cold-emails a subsidiary contact while an AE is already in Stage 4 with the parent account, or hot enterprise demos sit in a catch-all queue because a rep is out of office.

This skill designs an enterprise CRM lead-to-account (L2A) matching and ownership assignment engine—covering a fuzzy domain and parent-child subsidiary matching waterfall, named-account vs. territory vs. weighted round-robin precedence, OOO and capacity caps, SLA reassignment timers, and a routing QA test matrix.

## When to Use

- Standing up or refactoring LeanData, Chili Piper, HubSpot, or Salesforce routing graphs
- Fixing duplicate-account routing collisions, parent-child subsidiary leaks, or stalled SLAs
- Designing fair round-robin weights, OOO/vacation holdouts, and capacity caps across AE/SDR pods
- Auditing routing logic before a territory carve or fiscal-year territory reset

Do NOT use for:
- Pre-CRM form qualification, spam filtering, and MQL scoring thresholds — use `inbound-triage`
- Customer support ticket SLAs — use `sla-management`

## Authoritative Foundations

- **Matt Fisher / LeanData — Lead-to-Account Matching & Routing Graphs.** Solves the Salesforce Lead/Contact split via a deterministic matching waterfall (exact corporate domain → parent/ultimate-parent hierarchy → fuzzy name + geo/phone) before running ownership nodes.
- **Alina Vandenberghe / Chili Piper — Speed-to-Lead & Fair Distribution Rules.** Pairs instant calendar/ownership routing with strict round-robin calibration, OOO calendar-sync exclusions, and SLA-triggered auto-reassignment when a lead is untouched past threshold.
- **Jeff Ignacio — Territory & Routing Governance.** Establishes a clear precedence hierarchy (Named Account > Active Opportunity > Territory Segment > Round-Robin) and requires a pre-deploy QA test matrix so edge cases never hit production unverified.

## Step-by-Step Process

### Phase 1: Lead-to-Account (L2A) Matching Waterfall
1. **Free-Email & Junk Gate:** Separate personal/ISP domains (`gmail.com`, `yahoo.com`) from corporate domains; match personal emails only via secondary signals (company name + phone + IP/enrichment domain).
2. **Tiered Matching Waterfall:**
   - *Tier 1 (Exact):* Normalized root domain (`acme.com` → `Account.Website_Domain__c`), excluding multi-brand holding anomalies.
   - *Tier 2 (Parent-Child / Subsidiary):* Ultimate-parent D-U-N-S / Clearbit / ZoomInfo parent ID or known subsidiary domain alias table.
   - *Tier 3 (Fuzzy):* Normalized company name (stripping `Inc`, `LLC`, `GmbH`) + Country/State + Phone area-code tie-breaker.
3. **Tie-Breaker Rules:** When multiple accounts match, prefer: (a) Account with Open Opportunity > (b) Named/Customer Account > (c) Most recently updated Account > (d) Highest ARR/employee count.

### Phase 2: Ownership Assignment Precedence
Define a strict top-down precedence table so rules never conflict:
1. **Existing Customer / Open Opportunity:** Route to Account Owner / Opportunity Owner (or pod CSM+AE).
2. **Named / Strategic Account List:** Route to assigned Strategic AE/SDR pair regardless of employee-count band.
3. **Segment & Geo Territory:** Route by `Employee_Band × Region/Country` (e.g., Enterprise US-East, Mid-Market EMEA).
4. **Weighted Round-Robin:** Distribute remaining qualified leads using rep capacity weights (e.g., ramped rep `1.0`, ramping rep `0.5`, OOO `0.0`).

### Phase 3: OOO, Capacity Caps & SLA Escalation Timers
1. **OOO & Calendar Exclusion:** Sync PTO calendars or `Active_in_Rotation__c = FALSE` flag; never assign real-time inbound to OOO reps.
2. **Daily/Weekly Cap:** Enforce max active unworked leads per rep (e.g., `25/week` or `8/day`) before overflow routes to backup pool.
3. **SLA Reassignment Timers:** Specify exact response clocks by tier (e.g., Tier-1 Demo Request: `15 min` alert → `30 min` auto-reassign to next in pool → `60 min` manager escalation).

### Phase 4: Routing QA Test Matrix
Build at least 5 deterministic test cases covering: exact domain match, parent-child subsidiary match, free-email fallback, OOO/cap overflow, and SLA timeout reassignment.

## Output Format

Deliver a complete specification matching `templates/output-template.md`:
1. Routing Scope & System Stack
2. Lead-to-Account Matching Waterfall & Tie-Breakers
3. Ownership Assignment Precedence Table
4. OOO, Capacity Caps & SLA Escalation Timers
5. Routing QA Test Matrix (>=5 Scenarios)
6. Quality Check

## Quality Check

- [ ] Matching waterfall covers exact domain, parent-child subsidiary, and fuzzy rules plus tie-breakers
- [ ] Assignment precedence table orders Named/Open Opp, Territory, and Weighted Round-Robin cleanly
- [ ] OOO exclusion, capacity caps, and SLA auto-reassignment timers have explicit numeric thresholds
- [ ] QA test matrix includes >=5 concrete scenarios with expected owner and SLA outcomes

## Common Pitfalls

1. **Routing on raw email domain without subsidiary/parent mapping.** Leads from `aws.amazon.com` or acquired subsidiaries create duplicate accounts and bypass strategic AEs. *Fix:* Add a Tier-2 Ultimate-Parent / domain-alias lookup before net-new account creation.
2. **Round-robin without OOO or ramp weighting.** Sending hot demo requests to a rep on vacation tanks speed-to-lead. *Fix:* Gate every pool on calendar/OOO status and ramp weights.
3. **Shipping routing changes without a QA matrix.** Overlapping territory rules silently drop leads into the Admin queue. *Fix:* Run all >=5 QA scenarios in sandbox before publishing.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of LeanData L2A matching, Chili Piper speed-to-lead, and Ignacio territory governance
- `templates/output-template.md` — Enterprise L2A routing spec template with waterfall, precedence, SLA, and QA tables
- `scripts/check-output.py` — Executable validator enforcing matching waterfall, precedence order, SLA timers, and >=5 QA test cases

## Related Skills

- **inbound-triage**: Form qualification, spam filtering, and MQL scoring before routing
- **gtm-operations**: Broader RevOps operating cadence and territory planning
- **pipeline-management**: Stage progression and deal hygiene after routing
- **sla-management**: Cross-functional response-time agreements
- **crm-migration-playbook**: Preserving routing ownership during CRM cutovers
