# Email Deliverability — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of ColdIQ Multi-Channel Cadence, Eric Nowoslawski's Cold Email Infrastructure & 1:1 Backup Inbox Strategy, Jed Mahrle's Practical Prospecting, and Google Bulk Sender Guidelines.

## 1. Domain Isolation & 1:1 Backup Inbox Architecture (Nowoslawski)

Never send cold outbound from your primary corporate domain (`company.com`). Isolate reputation across secondary lookalike domains:

| Parameter | Standard Guardrail | Rationale |
|---|---|---|
| **Inboxes per Secondary Domain** | `2 – 3` mailboxes max (`<= 4` hard cap) | Limits blast radius if one inbox trips spam filters |
| **Daily Cold Sends per Inbox** | `25 – 35` cold emails/day (`<= 50` max incl. warmup) | Mimics natural human B2B correspondence |
| **1:1 Backup Inboxes** | Keep `1` warmed backup inbox per active inbox | Instant zero-downtime swap when an inbox degrades |
| **DNS Authentication** | SPF (`~all` or `-all`), `2048-bit` DKIM, DMARC (`p=none` -> `quarantine`) + custom tracking domain (or link-free plain text) | Mandatory baseline for Gmail/Yahoo/Microsoft |

## 2. 4-Week Domain & Inbox Warmup Schedule

| Week | Cold Sends / Inbox / Day | Warmup Sends / Day | Gate to Advance |
|---|---|---|---|
| **Week 1** | `0` | `10 -> 20` | SPF/DKIM/DMARC verified (`100%` pass) |
| **Week 2** | `0 – 5` | `25 -> 35` | Warmup inbox placement `>= 90%` |
| **Week 3** | `10 – 15` | `20 – 25` | Bounce `< 1.5%`, zero spam alerts |
| **Week 4+** | `25 – 35` | `15 – 20` (always-on maintenance) | Reply rate `>= 2%`, bounce `< 2%` |

## 3. Behavioral Discipline (70% of Deliverability)

- **Plain Text First:** Disable open-tracking pixels and strip HTML/images on Step 1–2 cold emails to eliminate tracking-domain reputation drag.
- **Pre-Send Validation Gate:** Run every list through independent email validation immediately before upload—never send to `invalid`, `disposable`, or stale (`> 90d`) exports.

## Operational Audit & Execution Checklist (`email-deliverability`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to ColdIQ Multi-Channel Cadence, Eric Nowoslawski Cold Email Infrastructure, Eric Nowoslawski 1:1 Backup Inbox Strategy, Jed Mahrle Practical Prospecting, Google Bulk Sender Guidelines rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (User says "set up SPF/DKIM/DMARC" or "configure DNS for email" →; User asks "how do I warm up a domain" or "what's the warmup schedule" →; User reports "my emails are going to spam" or "open rates dropped" →) and hands off cleanly to `adjacent GTM skills` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
