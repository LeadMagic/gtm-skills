# Lead Enrichment — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

### Lead Enrichment Report

### Enrichment Summary
- Records enriched (companies): [#] of [#] input = [%] coverage
- Records enriched (people): [#] of [#] input = [%] coverage
- Average company confidence: [0.XX]
- Average person confidence: [0.XX]
- Total enrichment cost: $[X.XX]
- Cost per record: $[X.XX]

---

### Waterfall Configuration

### Company Waterfall
| Layer | Provider | Trigger Condition | Fields Populated | Cost/Record | Records Processed |
|-------|----------|-------------------|-----------------|-------------|-------------------|
| 1 | Seed Data | Always | domain, name | $0.00 | [#] |
| 2 | Public/Free Domain Sources | Always | basic firmographics | $0.00 | [#] |
| 3 | Apollo | employee_count IS NULL | employees, revenue, industry | $0.03 | [#] |
| 4 | LeadMagic | employee_count IS NULL | employees, tech stack | $0.05 | [#] |
| 5 | Claude | industry IS NULL | description, norm | $0.02 | [#] |

### Person Waterfall
[Same structure]

---

### Enriched Company Data (sample)

| Domain | Company | Employees | Revenue | Industry | Tech Stack | Confidence | Source |
|--------|---------|-----------|---------|----------|------------|------------|--------|
| [.com] | [Name] | [###] | [$##M] | [Ind] | [tech1, tech2] | 0.85 | Apollo + LeadMagic |

---

### Enriched Person Data (sample)

| ID | Name | Title | Seniority | Email | Status | Company | Confidence | Source |
|----|------|-------|-----------|-------|--------|---------|------------|--------|
| [uuid] | [Name] | [Title] | [Level] | [e@.com] | [valid] | [.com] | 0.88 | LeadMagic |

---

### Normalization Log
- [N] company name conflicts resolved (details)
- [N] industry standardizations applied
- [N] title normalizations applied

---

### Quality Gate Report
- Tier 1 completeness: [%]
- Domain validity: [%] valid
- Cross-table consistency: [%] consistent
- Duplicates removed: [#]
- Records failing quality gate: [#]

---

### Cost Breakdown
| Provider | Records | Cost/Record | Total |
|----------|---------|-------------|-------|
| Apollo | [#] | $[X.XX] | $[X.XX] |
| LeadMagic | [#] | $[X.XX] | $[X.XX] |
| **Total** | **[#]** | | **$[X.XX]** |

## Frameworks Applied
- **DAMA-DMBOK Data Quality Dimensions**
- **Ziellab 3-Waterfall Architecture**
- **Winning by Design Data Model**

## Quality Check
Before delivering, verify:
- [ ] Are Company and Person tables in separate structures, joined by domain?
- [ ] Does the waterfall use domain matching, not company name?
- [ ] Does each provider in the waterfall have a clear trigger condition?
- [ ] Are costs tracked per provider and per record?
- [ ] Do confidence thresholds determine when to advance to the next provider?
- [ ] Are normalization rules documented for each conflict scenario?
- [ ] Are all Tier 1 fields populated or explicitly NULL?
- [ ] Have test records and duplicates been removed?
- [ ] Is the confidence score methodology documented?
- [ ] Would a downstream system know exactly which provider supplied which field?

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
