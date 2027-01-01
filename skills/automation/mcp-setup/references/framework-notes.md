# Mcp Setup — Framework Notes

Operational reference for `mcp-setup` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### Model Context Protocol Specification
MCP standardizes how agents discover tools, resources, and prompts. The key design principle is clear tool descriptions and predictable tool inputs/outputs.
### Anthropic — Tool Use Design Patterns
Tools should be narrowly described, unambiguous, and paired with verification steps. Agents need clear rules for when to call a tool and when to ask for confirmation.
### Least Privilege Access Control
Agents should receive the minimum access needed for the current task. Read-only first, write access only where the business process explicitly requires it.
### Audit Logging
Log every tool call: tool name, who triggered it, timestamp, and a short summary of inputs/outputs. Without this, you cannot debug mistaken CRM writes or sequence enrollments.

## Process & Threshold Guardrails

- **Phase 1: Inventory Tool Categories**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Define Tool Scope**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Configure MCP Client**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Add Guardrails**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Pair with n8n for Batch Execution**: Follow the phase sequence and verify inputs before advancing.
- **Phase 6: Test End-to-End**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Exposing too many tools.** Agents choose poorly when tool scope is noisy. Fix: only expose tools needed for the workflow.
2. **Write access by default.** A research agent should not mutate CRM. Fix: read-only first.
3. **No confirmation gates.** Agents can send or enroll by mistake. Fix: require user confirmation for external side effects.
4. **Secrets in config.** Public repos and logs leak keys. Fix: env vars or secret manager.
5. **No logging.** You cannot debug a tool call after the fact. Fix: log every call.
6. **Ambiguous tool descriptions.** Agents misuse tools with overlapping names. Fix: make tool names and descriptions specific.

## Artifact Quality Criteria

- [ ] Secrets are referenced through env vars, not hardcoded
- [ ] Tool permissions are least-privilege
- [ ] Side-effecting tools require confirmation
- [ ] Every tool has a clear description and input schema
- [ ] Audit logging captures tool name, input, output summary, timestamp, and actor
- [ ] Test workflow proves tools work end-to-end

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/byoai-headless-stack.md` | Domain reference material |
