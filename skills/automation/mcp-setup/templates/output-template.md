# Mcp Setup — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

### MCP Configuration Plan

### Servers
| Server | Tools | Permission | Side Effects | Approval Required |
|---|---|---|---|---|

### Tool Policies
- Read-only tools:
- Draft-only tools:
- Write tools:
- Forbidden actions:

### Client Config
[Configuration block with secrets referenced via env vars]

### Test Workflow
1.
2.
3.

### Observability
- Log destination:
- Fields captured:
- Alert conditions:

## Frameworks Applied
- **MCP Protocol Specification**
- **Anthropic Tool Use Design Patterns**
- **Least Privilege Access Control**

## Quality Check
Before delivering, verify:
- [ ] Secrets are referenced through env vars, not hardcoded
- [ ] Tool permissions are least-privilege
- [ ] Side-effecting tools require confirmation
- [ ] Every tool has a clear description and input schema
- [ ] Audit logging captures tool name, input, output summary, timestamp, and actor
- [ ] Test workflow proves tools work end-to-end

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
