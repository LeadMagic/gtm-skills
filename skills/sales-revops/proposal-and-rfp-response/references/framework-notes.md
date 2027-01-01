# Proposal & RFP Response — Framework & Operational Standards

## 1. Discovery-Readiness Gate (Pre-Proposal Filter)

Never generate a binding commercial proposal without verifying all three gates:

| Gate | Required Evidence | Fail Action |
| :--- | :--- | :--- |
| **Quantified Pain** | Baseline metric + operational/financial impact in buyer's words | Issue Discovery Gap List; schedule 15-min alignment call |
| **Economic Buyer** | Named budget holder confirmed (not just technical champion) | Request champion-brokered EB intro before pricing |
| **Decision Criteria** | Explicit evaluation rubric, security/legal path, and target date | Confirm Paper Process before sending SOW |

## 2. APMP Bid/No-Bid Scorecard Thresholds

Weights across all scorecard criteria MUST sum to **100%**.

| Weighted Score | Decision | Required Action |
| :--- | :--- | :--- |
| **75 – 100** | **BID** | Assign capture lead, SE, and schedule Red Team review |
| **55 – 74** | **CONDITIONAL BID** | Require VP Sales sign-off + clarify missing access/requirements |
| **0 – 54** | **NO-BID** | Send respectful decline; propose targeted discovery outside RFP |

### Auto-Disqualifiers (Immediate No-Bid)
- Zero pre-RFP discovery access AND < 5 business days to submission deadline.
- Mandatory non-negotiable requirement marked `Non-Compliant` with no workaround.
- Payment or liability terms violating company Deal Desk floor without exception path.

## 3. SOW Scope, Non-Goals & Acceptance Criteria

Every SOW must prevent post-signature scope creep by separating:
- **In-Scope Deliverables**: Named artifacts, integrations, and training sessions with counts.
- **Explicit Non-Goals**: At least 3 concrete exclusions (e.g., "Legacy data cleansing >12 months old", "Custom ERP connectors not listed in Section 3").
- **Acceptance Criteria**: Objective, testable pass/fail condition and a defined sign-off window (e.g., "5 business days from UAT delivery; silence constitutes acceptance").

## 4. Commercial Math Reconciliation Formula

For each annual/termed or one-time line item:
- `net_unit_price = unit_price * (1 - discount_pct / 100)`
- `line_total = round(qty * net_unit_price * (term_months / 12), 2)` (when `billing_basis` is annual rate) or `round(qty * net_unit_price, 2)` (when one-time/flat).
- `sum(line_total) == stated_total_tcv` within `$0.02` rounding tolerance.

## 5. Compliance Matrix Status Definitions

| Status | Meaning | Required Proposal Note |
| :--- | :--- | :--- |
| `Compliant` | Supported out-of-the-box in current GA release | Cite doc/feature reference |
| `Partial` | Supported via configuration, API, or partner | Describe exact implementation effort |
| `Roadmap` | Planned in committed engineering quarter | State target quarter + non-binding disclaimer |
| `Non-Compliant` | Not supported and not on committed roadmap | Explain alternative or flag as exception |
