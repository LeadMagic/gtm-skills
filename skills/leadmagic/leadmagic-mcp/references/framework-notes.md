# Leadmagic Mcp — Framework Notes

Operational reference for `leadmagic-mcp` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### Model Context Protocol Specification
MCP standardizes tool discovery and invocation. Good MCP design depends on narrow tool descriptions, predictable input schemas, and clear output formats.
### Anthropic — Tool Use Patterns
Agents use tools best when each tool has a specific job, the agent has a verification step, and side-effecting operations require confirmation.
### Agent-Enabled GTM
In GTM workflows, agents should use tools to gather and verify data, then produce drafts or recommendations. External actions like sending email or mutating CRM should stay gated.

## Process & Threshold Guardrails

- **Phase 1: Define Agent Jobs**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Configure MCP Client**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Define Agent Tool Rules**: Follow the phase sequence and verify inputs before advancing.
- 1. Call enrichment tools only when required to complete the user request.
- 2. Prefer batch calls when processing lists.
- 3. Verify email status before recommending outbound use.
- 4. Do not infer missing facts if a tool returns no result.
- 5. Ask for confirmation before writing to CRM or enrolling contacts.
- **Phase 4: Test Representative Workflows**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Treating MCP as magic.** Tools still need clear jobs. Fix: map tools to workflows.
2. **Too many calls.** Per-record calls waste time and credits. Fix: batch where supported.
3. **Skipping status interpretation.** Found data is not automatically usable. Fix: check status and confidence fields.
4. **Hardcoding secrets.** Config files leak. Fix: environment variables or secret manager.
5. **No confirmation gates.** Agent may mutate systems. Fix: require confirmation for writes and sends.
6. **Inventing missing data.** Empty result means unknown, not permission to guess. Fix: return unknown or ask for more input.

## Artifact Quality Criteria

- [ ] No API key is committed or shown in plaintext
- [ ] Enabled tool categories match the user workflow
- [ ] Agent rules distinguish lookup from external side effects
- [ ] Email-related workflows include validation/status handling
- [ ] Batch use is recommended for lists
- [ ] Test workflows cover account, contact, and signal use cases

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/agent-tool-guardrails.md` | Domain reference material |
| Deep-dive reference | `references/gtm-experts-outbound-index.md` | Domain reference material |
| Deep-dive reference | `references/mcp-patterns.md` | Domain reference material |
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
