# MCP Setup — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of the Model Context Protocol (MCP) specification, Anthropic tool-use design patterns, and Least-Privilege Access Control.

## 1. Permission Tiering & Least-Privilege Matrix

Never connect GTM MCP servers with blanket admin tokens. Scope every server into one of four explicit permission tiers:

| Tier | Allowed Capabilities | Example GTM Tools | Approval Policy |
|---|---|---|---|
| **Tier 1 — Read / Lookup** | Search, read CRM records, check credits, query analytics | `search_people`, `get_account`, `queryDataset` | Auto-approved |
| **Tier 2 — Draft / Stage** | Create draft emails, draft support replies, stage notes | `create_draft`, `addGeneratedReply`, `createNote` | Auto-approved (zero external send) |
| **Tier 3 — Mutate / Spend** | Bulk enrichment jobs, CRM field updates, sheet runs | `submit_detected_bulk_job`, `update_record` | Explicit human confirmation + cost preview |
| **Tier 4 — External Send / Billing** | Send live emails, enroll sequences, transfer money, delete data | `send_message`, `replyToThread`, `requestSendMoney` | Mandatory per-action human sign-off |

## 2. Anthropic Tool-Use & Context Guardrails

- **Token & Payload Hygiene:** Large CRM/analytics responses bloat context and degrade reasoning. Cap list queries (`limit <= 25`), use `minimal_output` flags where available, and write large exports to files rather than pasting raw JSON.
- **Idempotency Before Mutation:** Always run a read/lookup (`get_record` / `search_records`) before creating or updating CRM entities to prevent duplicate accounts or contacts.
- **No Secret Leakage:** Store API keys and OAuth tokens in 1Password/environment managers—never hardcode credentials in `.cursor/mcp.json` committed to git or in tool prompts.

## 3. Audit Logging & Failure Recovery

Log `(timestamp, agent_id, server, tool_name, target_record_id, outcome)` for all Tier 2–4 calls. On `401`/`403` auth errors, stop and re-authenticate via OAuth rather than retrying in a loop; on `429` rate limits, respect `Retry-After` backoff.
