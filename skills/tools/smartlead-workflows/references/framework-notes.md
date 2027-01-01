# Smartlead Workflows — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Smartlead Help Center workflows, Eric Nowoslawski's Cold Email Infrastructure, and Google & Yahoo 2024 Bulk Sender Requirements.

## 1. Smartlead Campaign & API/Webhook Architecture

Smartlead is built for **high-control RevOps & agency workflows** combining unlimited sender rotation, ESP matching, and webhook-driven CRM sync:

| Configuration | Production Standard | Operational Guardrail |
|---|---|---|
| **Mailbox Volume** | `25 – 35` cold sends/day/inbox; `2–3` inboxes/domain | Never exceed `50` total sends/day incl. warmup |
| **ESP Matching** | Enabled (Google -> Google, Outlook -> Outlook) | Requires balanced Google Workspace + M365 sender pool |
| **Plain Text & Tracking** | `Send as plain text` ON; `Disable open tracking` ON | Protects inbox placement on strict corporate filters |
| **Webhook Events** | Subscribe to `EMAIL_REPLIED`, `LEAD_CATEGORY_UPDATED`, `EMAIL_BOUNCED` | Route positive replies (`Interested`) to Slack + CRM within `< 60s` |

## 2. Smartlead Master Inbox & Subsequence Routing

- **Automated Subsequences:** Trigger a **2-step OOO Subsequence** (`wait until return date + 2d`) or **Information Request Subsequence** only for verified soft-intent tags—never auto-reply to `Interested` leads (route straight to human AE/SDR).
- **Domain-Level Kill Switch:** Configure Smartlead's automated bounce-protection threshold (`>= 2.5%` bounce pauses campaign) and swap degraded inboxes with pre-warmed 1:1 backup inboxes immediately.

## 3. CRM Deduplication & Suppression

Sync Smartlead `Global Blocklist` via API/n8n whenever a new CRM deal opens (`Stage >= Discovery`) or a customer signs, preventing active prospects from receiving cold sequence follow-ups.

## Operational Audit & Execution Checklist (`smartlead-workflows`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Smartlead Help Center** — Connect mailboxes, enable warmup, set per-mailbox limits and rotation, and route replies to the master inbox.; **Eric Nowoslawski — Cold email infrastructure** — Cold email infra at scale — 2 inboxes/domain, backup inboxes, Creative Ideas testing.; **Google and Yahoo — Bulk sender requirements (2024)** — Authenticate with SPF, DKIM, and DMARC, keep spam complaints below 0.3%, and honor unsubscribes quickly.) and hands off cleanly to `adjacent GTM skills` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
