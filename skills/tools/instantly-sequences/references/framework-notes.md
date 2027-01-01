# Instantly Sequences — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Instantly Help Center configuration, Eric Nowoslawski's Cold Email Infrastructure, and Google & Yahoo 2024 Bulk Sender Requirements.

## 1. Instantly Workspace & Sender Pool Architecture

Instantly excels at rapid campaign deployment across pooled secondary domains. Enforce strict **account-level** and **campaign-level** limits:

| Setting | Recommended Production Value | Why It Matters |
|---|---|---|
| **Daily Cold Limit / Inbox** | `25 – 30` cold emails + `15 – 20` warmup/day | Keeps sender reputation inside safe Google/M365 envelopes |
| **Minimum Time Gap** | `7 – 12` minutes + random variation | Avoids burst-sending fingerprints |
| **Open Tracking** | **Disabled** (text-only mode enabled) | Eliminates tracking-pixel spam triggers & bot-open false positives |
| **Stop on Auto-Reply / Reply** | **Enabled** (plus stop all leads at same company domain on positive reply) | Prevents multi-threading collisions mid-conversation |
| **ESP Matching** | Enabled where sender pool has both Google & Outlook | Improves provider-to-provider inbox placement |

## 2. Spintax & Copy Hygiene

- Use subtle **semantic spintax** on greetings, sign-offs, and transition phrases so identical templates are not flagged by content-hash filters across `500+` sends.
- Keep Step 1 `< 90` words, **zero links**, **zero images**, and **zero HTML attachments**.

## 3. Global Blocklist & Bounce Auto-Pause

Upload customer domains, competitors, and DNC lists to Instantly's **Global Blocklist** before launching any campaign. Monitor Unibox daily and pause any sending account whose 7-day bounce rate exceeds `2.0%` or warmup score drops below `90%`.

## Operational Audit & Execution Checklist (`instantly-sequences`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Instantly Help Center** — Connect sending accounts, enable warmup, and set per-account daily limits and campaign schedules before launch.; **Eric Nowoslawski — Cold email infrastructure** — Cold email infra at scale — 2 inboxes/domain, backup inboxes, Creative Ideas testing.; **Google and Yahoo — Bulk sender requirements (2024)** — Authenticate with SPF, DKIM, and DMARC, keep spam complaints below 0.3%, and honor unsubscribes quickly.) and hands off cleanly to `adjacent GTM skills` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
