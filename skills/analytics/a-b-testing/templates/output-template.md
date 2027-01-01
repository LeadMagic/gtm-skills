# A B Testing — Deliverable

## Context
- **Company / product:** [Company or product name]
- **Target segment / ICP:** [Primary ICP, segment, or cohort]
- **Owner:** [Deliverable owner]
- **Date:** [YYYY-MM-DD]

## Summary
[One paragraph: what this deliverable decides, changes, or enables, and the primary target metric]

## Core Output

### [Test Name] — Experiment Report

### Hypothesis
IF we [change], THEN [metric] will [direction] by [magnitude], BECAUSE [rationale].

### Experiment Design
- **Test Type**: A/B/n (n variants + control)
- **Variants**: Control vs A vs B [descriptions]
- **Primary Metric**: [metric name]
- **Guardrail Metrics**: [metric names with thresholds]
- **Sample Size Required**: N per variant
- **Test Duration**: [start date] to [end date] (X days)

### Results
| Metric | Control | Variant A | Variant B | Winner? |
|--------|---------|-----------|-----------|---------|
| Sent | N | N | N | - |
| Open Rate | X% | X% | X% | - |
| Reply Rate | X% | X% | X% | - |
| Meeting Rate | X% | X% | X% | - |

### Statistical Analysis
- **Method**: Chi-square test of independence (proportions)
- **Control vs Variant A**: p = X.XXX (significant / not significant at 95%)
- **Control vs Variant B**: p = X.XXX (significant / not significant at 95%)
- **Confidence Interval**: [lower bound] to [upper bound]
- **Practical Significance**: [effect size] — [meaningful / not meaningful]

### Segment Analysis
| Segment | Control Reply% | Variant Reply% | Lift | Significance |
|---------|---------------|----------------|------|-------------|
| SMB | X% | X% | +X% | p=X.XX |
| Enterprise | X% | X% | -X% | p=X.XX |

### Decision
**SCALE / ITERATE / STOP / KILL**
- Rationale: [specific evidence for decision]
- Action: [specific next step with timeline]

### Learnings Archived
- [Key insight 1]
- [Key insight 2]

---

### Test Backlog (ICE-Prioritized)
| Rank | Test Idea | I | C | E | ICE | Sample Needed | Dependencies |
|------|-----------|---|---|---|-----|--------------|-------------|
| 1 | ... | 9 | 7 | 8 | 8.0 | 2,000/variant | None |
| 2 | ... | 8 | 6 | 9 | 7.7 | 5,000/variant | Test 1 must complete |

---

### 90-Day Testing Roadmap
[Monthly breakdown of scheduled tests, expected learnings, and resource requirements]

## Frameworks Applied
- **GrowthHackers ICE**
- **Sean Ellis Experimentation**
- **Optimizely Statistical Engine**

## Quality Check
Before delivering, verify:
- [ ] Is every test documented with a formal hypothesis in if-then-because format?
- [ ] Has power analysis confirmed the required sample size is achievable?
- [ ] Are primary metrics downstream (reply rate, meeting rate), not vanity (open rate)?
- [ ] Is the test duration fixed in advance with no early stopping (except harm detection)?
- [ ] Are statistical tests correctly applied (chi-square for proportions, t-test for continuous)?
- [ ] Has practical significance been assessed separately from statistical significance?
- [ ] Is segment analysis included to prevent masking effects?
- [ ] Are negative/null results being documented, not discarded?
- [ ] Would a growth experimentation specialist approve the methodology?

## Next Steps
1. [Immediate action — owner — due date]
2. [Follow-up milestone — owner — due date]
3. [Review / measurement checkpoint — owner — due date]
