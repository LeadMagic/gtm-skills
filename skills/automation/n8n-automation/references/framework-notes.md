# n8n Automation — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of n8n webhook/HTTP workflow architecture, Jen Igartua's RevOps automation maturity model, and HubSpot API rate-limit engineering.

## 1. Production Workflow Architecture & Reliability

n8n workflows in RevOps fail silently when built as linear happy-path chains. Every production workflow requires:

| Component | Standard Pattern | Operational Threshold |
|---|---|---|
| **Webhook Ingestion** | `Webhook` node responds `202 Accepted` immediately -> downstream processing | Respond `< 500 ms` to avoid CRM/Stripe webhook timeouts |
| **Error Workflow** | Dedicated global `Error Trigger` workflow posting to `#revops-alerts` | Includes `workflow_name`, `execution_id`, `failed_node`, and payload ID |
| **Rate-Limit Protection** | `Split In Batches` (`25–50` items) + `Wait` node (`250–1000 ms`) | Stay `< 75%` of HubSpot (`100 req/10s` OAuth) or Salesforce daily API limits |
| **Idempotency Check** | Lookup by external event ID or CRM `external_id` before `Create` | Zero duplicate contacts/deals on webhook retries |

## 2. HTTP Request Node & Retry Configuration

- Enable **Retry On Fail** (`max_tries = 3`, `wait_between_tries = 2000 ms`) on external HTTP nodes for transient `429` / `502` / `503` responses.
- Never retry `400` (bad payload) or `401`/`403` (auth) errors—route those immediately to the Error Workflow.
- Always validate required JSON keys with an `IF` node (`{{$json.email}}` exists and matches regex) before calling paid enrichment or CRM write endpoints.

## 3. Jen Igartua — RevOps Automation Governance

- **Document Before Automating:** Every n8n workflow must have a named RevOps owner, a linked runbook, and an explicit **kill switch** (environment flag or active toggle) before production activation.
- **Staging vs. Production:** Test webhooks against a HubSpot/Attio sandbox or test-record filter (`email contains +n8ntest`) before removing the guard.

## Operational Audit & Execution Checklist (`n8n-automation`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**n8n docs — Workflows, webhooks, and HTTP Request node** — Build GTM glue with webhook triggers, HTTP nodes, and a dedicated error workflow for failed runs.; **Jen Igartua (Go Nimbly) — RevOps automation maturity** — Automate stable, well-defined processes first; automating a broken process only makes it fail faster.; **HubSpot developer docs — API limits and webhooks** — Batch requests and back off on rate-limit responses when n8n writes to the CRM.) and hands off cleanly to `n8n-toolkit, clay-automation, mcp-setup, api-enrichment, crm-integration` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
