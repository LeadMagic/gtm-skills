# LeadMagic MCP — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of the Model Context Protocol (MCP) specification, Anthropic tool-use patterns, and agent-enabled GTM guardrails.

## 1. Tool Selection & Credit-Safe Execution Rules

LeadMagic MCP exposes discovery, enrichment, validation, and bulk/table tools. Follow strict cost-control sequencing:

| Task | Preferred MCP Tool | Cost & Safety Rule |
|---|---|---|
| **Check Credits / Estimate** | `check_credit_balance`, `preview_cost` | Always free—run before any bulk job or multi-row fill |
| **Single Company Briefing** | `account_intel` (or `enrich_company`) | Prefer `company_domain` (e.g., `stripe.com`) over company name |
| **Single Role Holder** | `find_people_by_role` | Report a miss cleanly—never fall back to noisy broad `search_people` loops |
| **Leadership / Buying Group** | `find_decision_makers` | Returns structured leadership; enrich email/mobile only when requested |
| **> 5 Rows / CSV Lists** | `process_attached_csv` / `submit_detected_bulk_job` / Sheets | Never loop single-row enrichment calls over `> 5` rows |

## 2. Confirmation Gates & Output Verification

- **Confirmation Tokens:** Bulk jobs, cloud CRM/sequencer imports, deletes, and paid table runs return `needs_confirmation + confirmation_token`. Present the exact credit/row scope to the user and retry with the token **only** after explicit approval.
- **Zero Invented Data:** Never fabricate emails, phone numbers, domains, or company facts if a lookup returns `not_found`.
- **Outbound Gate:** Always verify emails (`validate_work_email` / status `valid`) before recommending sequence enrollment.

## Operational Audit & Execution Checklist (`leadmagic-mcp`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to MCP Protocol Specification, Anthropic Tool Use Patterns, Agent-Enabled GTM rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (Client:; Server name:; Required env vars:) and hands off cleanly to `mcp-setup, ai-sdr-setup, leadmagic-integrations` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
