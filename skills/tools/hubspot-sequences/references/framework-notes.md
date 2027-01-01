# HubSpot Sequences — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of HubSpot Knowledge Base Sequences, Google & Yahoo 2024 Bulk Sender Requirements, and Outreach Sales Engagement Cadence Design.

## 1. HubSpot Sequence Guardrails (1:1 Sales Email vs. Marketing Bulk)

HubSpot Sequences send through **connected rep inboxes** (Google Workspace / M365) and are strictly for **1:1 sales engagement**, never cold bulk blasts:

| Parameter | HubSpot Operational Limit / Standard | Consequence of Breach |
|---|---|---|
| **Daily Send Cap per Rep Inbox** | `<= 100 – 150` sequence emails/day (keep cold `<= 40/day`) | Google/M365 throttling or account suspension |
| **Auto-Unenroll Triggers** | Reply to any email, meeting booked, or bounce/unsubscribe | Prevents embarrassing "still following up?" after a call is booked |
| **Unsubscribe Link** | Enable native HubSpot sequence unsubscribe link on cold touches | Required for 2024+ sender compliance & spam `< 0.1%` |
| **Sender Reputation** | Never enroll unverified scraped lists in HubSpot Sequences | Protects primary corporate domain reputation |

## 2. Multi-Channel Sequence Cadence (14–21 Days)

Structure high-converting HubSpot sequences across **email + manual call/LinkedIn tasks** (`6–8` touches total):
- **Day 1:** Automated Email 1 (relevance-first hook, `< 100` words, zero attachments).
- **Day 2:** Manual Task — LinkedIn profile view + connection request (no pitch).
- **Day 4:** Automated Email 2 (threaded reply with 1 concrete peer metric/insight).
- **Day 7:** Manual Task — Phone call + voicemail referencing Email 1.
- **Day 12–18:** Value-add resource + clean breakup ("Close the loop" permission check).

**Anti-Pattern:** Relying on HubSpot Sequences for high-volume cold outbound from your primary `@company.com` domain—use dedicated secondary domains via `sending-platforms` for cold scale, and keep HubSpot Sequences for warm inbound/SQL/account-based touches.

## Operational Audit & Execution Checklist (`hubspot-sequences`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**HubSpot Knowledge Base — Sequences** — Configure enrollment, task steps, and automatic unenrollment on reply or meeting booked; sequences send from each rep's connected inbox.; **Google and Yahoo — Bulk sender requirements (2024)** — Authenticate with SPF, DKIM, and DMARC, keep spam complaints below 0.3%, and respect per-inbox daily volume.; **Outreach — Sales Engagement Cadence Design** — Sequence governance, task-based selling, and CRM-locked cadences.) and hands off cleanly to `adjacent GTM skills` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
