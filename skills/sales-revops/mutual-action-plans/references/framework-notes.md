# Mutual Action Plans — Framework Notes

## 1. Backward-Scheduling Rules (Force Management & Caponi)

1. **Start from Go-Live, not Quarter-End:** Buyers care when their team gets value, not when your fiscal quarter closes. Anchor `Target Go-Live Date` first, subtract onboarding lead time to set `Target Signature Date`, and subtract Paper-Process lead times from there.
2. **Parallelize Paper Process:** Kick off Security, Privacy/DPA, and Legal MSA review simultaneously on Day 1 of commercial engagement.
3. **Require Observable Exit Evidence:** A milestone is only complete when an artifact exists (e.g., `"InfoSec approval email received"`, `"Clean MSA PDF circulated"`, `"PO # issued"`).

## 2. Typical Enterprise Lead-Time Benchmarks (Hypothetical Planning Ranges)

*Note: Use these as hypothetical starting assumptions and confirm actual SLAs with the buyer's Champion.*

| Track | Mid-Market Typical | Enterprise Typical |
|---|---|---|
| Security / InfoSec Review | 5–10 business days | 15–25 business days |
| Privacy / DPA Review | 3–5 business days | 10–15 business days |
| Legal MSA Redlines | 5–10 business days | 15–20 business days |
| Procurement / Vendor Setup | 3–7 business days | 10–15 business days |

## 3. Worked Hypothetical MAP Excerpt

*Note: All company names, dates, and figures below are hypothetical examples.*

- **Account:** Northstar Freight (hypothetical)
- **Target Signature Date:** `2026-11-24` | **Target Go-Live Date:** `2026-12-15` | **Last Confirmed Date:** `2026-10-28`
- **Paper-Process Swimlane:**
  - `P1` Security Review: `2026-10-29` -> `2026-11-10` (Buyer: CISO Office; Seller: Security Eng)
  - `P2` Privacy / DPA: `2026-10-29` -> `2026-11-11` (Buyer: Privacy Counsel; Seller: Legal Ops)
  - `P3` Legal MSA Redlines: `2026-11-02` -> `2026-11-17` (Buyer: Commercial Legal; Seller: Deal Desk)
  - `P4` Procurement & PO: `2026-11-12` -> `2026-11-20` (Buyer: Procurement Lead; Seller: AE)
  - `P5` Final Signature (`depends on P1, P2, P3, P4`): `2026-11-24` -> `2026-11-24`
