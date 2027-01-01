# Api Enrichment — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

### API Enrichment Pipeline Plan

### Fields Owned
| Field | Source Priority | Freshness Rule | CRM Write Rule |
|---|---|---|---|

### Provider Waterfall
| Step | Provider Type | Trigger | Stop Condition | Cost Guardrail |
|---|---|---|---|---|

### Request Contract
- Required inputs:
- Idempotency key:
- Retry policy:
- Webhook policy:

### Monitoring
- Coverage:
- Cost:
- Errors:
- Latency:

## Frameworks Applied
- **REST API Best Practices**
- **Bulk Enrichment Patterns**
- **DAMA-DMBOK Data Quality Dimensions**
- **Idempotent API Design**

## Quality Check
Before delivering, verify:
- [ ] Every field has source attribution
- [ ] Retry logic is idempotent
- [ ] Provider calls stop when required fields are found
- [ ] CRM writes cannot duplicate records
- [ ] Rate limits and cost ceilings are defined
- [ ] Webhooks include verification and dedupe
- [ ] Monitoring covers coverage, cost, errors, latency, and CRM writes

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
