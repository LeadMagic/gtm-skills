# ICP Scoring — Deliverable

## Context
- **Company / product:** DockPulse (Logistics Dock Scheduling)
- **Target segment / ICP:** Mid-market US 3PL & cold-storage operators (200-2000 employees)
- **Owner:** Jesse Ouellette
- **Date:** 2026-12-30

## Summary
Defines the 4-dimension weighted ICP scoring model, hard-exclusion rules, buying committee map, and persona language banks used to prioritize Tier 1 outbound accounts and gate MQL routing.

## Core Output

### ICP Scoring Model: DockPulse

### Scorecard Summary

| Dimension | Weight | Max Points |
|-----------|--------|------------|
| Firmographic | 40% | 100 |
| Technographic | 30% | 100 |
| Behavioral | 20% | 100 |
| Intent | 10% | 100 |

**Composite Formula:** ICP Score = (F x 0.40) + (T x 0.30) + (B x 0.20) + (I x 0.10)

**Tier Thresholds:** A: 80-100 | B: 60-79 | C: 40-59 | D: <40

### Negative Persona Catalog

| Persona | Attributes | Override Rule |
|---------|-----------|---------------|
| Excluded Industry | Gambling, Adult, Sanctioned | Score = 0 (Excluded) |
| Below Minimum ACV | Employees < 25 | Score = 0 (Excluded) |
| Competitive Lock-in | Multi-year LegacyWMS add-on | Score <= 20 (Excluded) |

### Buying Committee Map

| Tier | Economic Buyer | Champion | Technical Evaluator | End User | Procurement |
|------|---------------|----------|---------------------|----------|-------------|
| A | VP Operations | Director of Warehouse Ops | Head of IT / Security | Dock Dispatcher | Procurement Manager |
| B | COO / GM | Ops Manager | IT Systems Admin | Yard Coordinator | Finance Lead |

## Frameworks Applied
- **Winning by Design SPICED**
- **Force Management MEDDICC**
- **Gartner Buying Committee Research**

## Quality Check
- [x] Weights sum to 100%
- [x] Negative persona hard exclusions defined
- [x] Buying committee map covers Economic Buyer and Champion

## Next Steps
1. Backtest weights against 50 historical closed-won/lost deals — RevOps — 2027-01-05
2. Sync Tier 1 accounts into outbound sequencer — SDR Lead — 2027-01-08
3. Review quarterly tier conversion lift — Jesse Ouellette — 2027-03-31
