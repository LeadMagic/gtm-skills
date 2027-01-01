# Hiring Contractors — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of IRS Common-Law Control Rules, California AB5 (ABC Test), and Deel international contractor compliance standards.

## 1. Classification Risk: IRS Common Law & California AB5 (ABC Test)

Misclassifying a full-time employee as a `1099` / independent contractor triggers back-taxes, `20%–40%` penalties, and IP-ownership disputes. Under the strict **ABC Test**, a worker is an employee unless **all three** hold:

| Prong | Requirement for Contractor Status | Common SaaS Violation |
|---|---|---|
| **A — Free from Control** | Worker controls *how* and *when* work is performed | Requiring fixed `9–5` Slack hours, daily standups, and company-mandated tools |
| **B — Outside Usual Business** | Work is outside the hiring entity's core business | Hiring a "contractor" AE to sell your core SaaS full-time alongside W-2 AEs |
| **C — Independent Trade** | Worker has an established business/LLC serving multiple clients | Worker derives `100%` of income from your startup for `12+` months |

## 2. Deel International & IP Protection Guardrails

- **Written Agreement Before Day 1:** Every contractor agreement must include explicit **Work-Made-for-Hire + Present IP Assignment** (`"hereby assigns"`), confidentiality/NDA, and clear deliverable-based milestones (never hourly salary equivalents without SOW scope).
- **EOR vs. Contractor:** If a foreign hire works full-time, exclusively for you, under manager direction, use an **Employer of Record (EOR)** rather than a cross-border contractor agreement to avoid permanent-establishment and local labor-law penalties.

## 3. Trial-to-Hire & Security Offboarding

Cap initial contractor SOWs at **30–60 days** with a defined deliverable rubric. Provision least-privilege, time-boxed access (`SSO`/contractor email) and revoke all tokens within `2 hours` of contract end.

## Operational Audit & Execution Checklist (`hiring-contractors`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**IRS — Independent contractor or employee (common-law rules)** — Classify workers by behavioral control, financial control, and the relationship; misclassification creates tax liability.; **California AB5 — ABC test** — California presumes employment unless all three ABC conditions are met; check state rules before engaging a contractor.; **Deel — International contractor agreements** — Use localized contracts and compliant payments for cross-border contractors, including IP assignment.) and hands off cleanly to `hiring-agencies, sales-team-building, building-saas, solo-founder-gtm` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
