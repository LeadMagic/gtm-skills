# Leadmagic Bulk Enrichment — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

### LeadMagic Bulk Enrichment Plan

### Input File Requirements
- Required columns:
- Optional columns:
- Suppression rules:

### Batch Plan
| Batch | Records | Segment | Action | Retry Rule |
|---|---|---|---|---|

### Result Handling
| Status | CRM Action | Sequencer Action | Notes |
|---|---|---|---|

### Export Map
| LeadMagic Field | Destination Field | Overwrite Rule |
|---|---|---|

## Frameworks Applied
- **DAMA-DMBOK Data Quality Management**
- **CSV Batching Best Practices**
- **Data Quality Management**

## Quality Check
Before delivering, verify:
- [ ] Input file has enough identity/company fields
- [ ] Suppression rules are applied before enrichment
- [ ] Batch sizes are safe to retry
- [ ] Every output status has a downstream action
- [ ] CRM writes are idempotent
- [ ] Existing human-owned CRM fields are protected
- [ ] Sequencer export excludes invalid and suppressed records

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
