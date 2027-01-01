# Data Enrichment Strategy — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

Enrichment strategy document:
```
# Enrichment Architecture for [Company]

## Current State
- Volume: X contacts/month
- Current providers: [list]
- Coverage: X%
- Cost: $X/month

## Recommended Stack
- Primary: [provider]
- Fallbacks: [providers in order]
- Verification: [provider]
- Orchestration: Clay / n8n / API

## Waterfall Design
- Email waterfall: [ordered list]
- Company waterfall: [ordered list]
- Phone waterfall: [ordered list]

## Cost Model
- Platform: $X/mo
- Provider credits: $X/mo (est. X contacts × $Y/contact)
- Verification: $X/mo
- Total: $X/mo

## Implementation Timeline
- Week 1: Provider setup
- Week 2: Pilot (500 contacts)
- Week 3: Validation and tuning
- Week 4: Production rollout
```

## Frameworks Applied
- **DAMA-DMBOK Data Quality Dimensions**
- **Ziellab 3-Waterfall Architecture**

## Quality Check
- [ ] Provider selection matched to ICP segment and geography
- [ ] Waterfall ordered by cost-per-hit, not just coverage
- [ ] Verification step included after every email finder
- [ ] Data hygiene cadence defined
- [ ] Cost model complete (platform + credits + verification)
- [ ] Build-vs-buy decision documented with rationale

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
