# Deliverability Monitoring — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of M3AAWG sender best practices, Google Postmaster Tools v2, Microsoft Outlook.com/SNDS (May 2025 alignment rules), Validity inbox placement, and DMARC.org specifications.

## 1. Thresholds & Auto-Pause Guardrails

"Delivered" (SMTP `250 OK`) does not mean inbox placement. Monitor placement, complaints, and bounces daily across every sending domain:

| Metric | Green (Healthy) | Yellow (Investigate) | Red (Auto-Pause Domain) |
|---|---|---|---|
| **Hard Bounce Rate** | `< 1.0%` | `1.0% – 2.0%` | `> 2.5%` |
| **User-Reported Spam (Postmaster)** | `< 0.10%` | `0.10% – 0.25%` | `>= 0.30%` (Google/Yahoo hard cap) |
| **Inbox Placement (Seed Test)** | `>= 85%` | `70% – 84%` | `< 70%` |
| **Reply Rate (Cold Outbound)** | `>= 3.0%` | `1.5% – 2.9%` | `< 1.0%` across `>= 500` sends |

## 2. Google Postmaster v2 & Microsoft May 2025 Enforcement

- **Google Postmaster Tools v2:** Track **Compliance Status** (`Compliant` / `Needs work`) alongside `User-reported spam rate` (24h–7d lag). Ensure SPF, DKIM, DMARC, and RFC 8058 one-click unsubscribe for bulk streams.
- **Microsoft Outlook.com/Hotmail/Live (May 5, 2025):** Domains sending `> 5,000/day` to consumer Microsoft domains require strict SPF, DKIM, and DMARC with `From` alignment or face `550 5.7.515` rejections. **Note:** SNDS requires dedicated IP ownership; shared-IP Google Workspace/M365 senders use JMRP for complaint feeds and cannot register shared provider IPs in SNDS.

## 3. DMARC Aggregate (`rua`) & Blacklist Triage

Parse weekly DMARC XML reports to catch unauthorized shadow senders (marketing tools, forgotten CRMs) failing alignment. Check Spamhaus (`DBL`/`SBL`), Barracuda, and SORBS daily; rotate affected secondary domains out immediately into a 14-day cooldown rather than blasting through a listing.

## Operational Audit & Execution Checklist (`deliverability-monitoring`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to M3AAWG Best Practices, Google Postmaster Guidelines, Microsoft SNDS rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (User says "check my deliverability" or "domain health check" → activate this skill; User mentions "bounce rate is high" or "emails going to spam" → use this skill for diagnosis; User asks "is my domain blacklisted" or "blacklist check" → activate monitoring module) and hands off cleanly to `domain-infrastructure, cold-email-strategy, campaign-analytics, sending-platforms` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
