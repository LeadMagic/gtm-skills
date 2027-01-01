# Proposal & RFP Response: Acme Logistics — 2026-12-30

## Discovery-Readiness Gate

- **Gate Status:** PASS
- **Quantified Pain:** Manual dock-scheduling delays cost $42,000/month in carrier detention fees across 3 East Coast hubs.
- **Economic Buyer:** Maya Chen, VP Operations — confirmed $150K Q1 ops budget authority.
- **Decision Criteria:** (1) <15-min API sync latency, (2) Okta SAML SSO, (3) 4-week go-live before 2027-02-01.

## RFP Bid/No-Bid Scorecard

| Criterion | Weight (%) | Score (0-100) | Weighted Points | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| Strategic & ICP Fit | 25 | 88 | 22.00 | Tier-1 mid-market logistics profile |
| Champion & EB Access | 25 | 80 | 20.00 | Pre-RFP discovery completed with VP Ops |
| Technical Compliance | 25 | 92 | 23.00 | SOC2 Type II + Okta SAML native |
| Delivery & Margin | 25 | 84 | 21.00 | 4-week Q1 onboarding slot confirmed |
| **Total** | **100** | — | **86.00** | **Decision: BID** |

## Champion-Forwardable Executive Summary

Acme Logistics currently loses $42,000 per month in carrier detention fees because dispatchers reconcile dock schedules manually across three East Coast hubs. By automating carrier check-in and real-time slot allocation, Acme targets a 60% reduction in detention fees ($302,400 annualized savings) within 90 days of launch.

## SOW Scope, Non-Goals & Acceptance Criteria

### In-Scope Deliverables
- Production and staging workspaces for 3 East Coast hubs with Okta SAML 2.0 SSO
- REST webhook integration to Acme WMS dispatch queue

### Explicit Non-Goals
- Legacy detention invoice back-audits prior to 2027-01-01
- Custom SAP S/4HANA ERP module development
- On-premise hardware or kiosk installation

### Acceptance Criteria
- Staging integration passes 50-shipment load test with <15-minute sync latency; Maya Chen signs off within 5 business days of UAT delivery.

## Commercial Line Items & Reconciled TCV

| Line Item | Qty | Unit Price ($) | Discount (%) | Term (Months) | Line Total ($) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Enterprise Hub License | 100 | 120.00 | 10 | 12 | 10800.00 |
| Implementation & SSO Setup | 1 | 2500.00 | 0 | 12 | 2500.00 |
| **Total TCV** | — | — | — | — | **13300.00** |

## Requirement Compliance Matrix

| Req ID | Requirement | Status | Owner | Evidence / Notes |
| :--- | :--- | :--- | :--- | :--- |
| REQ-01 | Okta SAML 2.0 SSO | Compliant | SE Lead | Native GA integration |
| REQ-02 | SOC2 Type II Report | Compliant | Security | Current 2026 report under NDA |
