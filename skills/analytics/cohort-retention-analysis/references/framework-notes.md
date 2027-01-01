# Cohort Retention Analysis — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented analytics methodologies. Practitioner and company names are cited solely for educational reference.

## 1. Brian Balfour — Retention Curves & PMF Flattening

**Core Premise:** Retention is the foundation of sustainable growth. Plotting `% retained` over cohort age (`M0, M1, M2...`) reveals whether a product delivers recurring value:
- **Flattening Curve:** Reaches a stable horizontal asymptote (e.g., 65% at M6–M12) -> strong PMF within that segment.
- **Declining Curve:** Continues trending toward 0% -> poor ICP fit or broken recurring habit loop; scaling paid acquisition pours water into a leaky bucket.

### Diagnosing by Curve Inflection
| Inflection Window | Dominant Failure Mode | Primary Lever |
|---|---|---|
| **M0 -> M1 (Short-Term)** | Failed onboarding / time-to-value | Guided setup, activation checklist, faster "aha" moment |
| **M2 -> M6 (Mid-Term)** | Weak core habit / shallow workflow adoption | Lifecycle nudges, team multi-player adoption, integrations |
| **M6+ (Long-Term)** | Competitive displacement / pricing mismatch | Value-aligned packaging, QBRs, expansion triggers |

## 2. Lenny Rachitsky — B2B SaaS Retention Benchmarks

**Core Premise:** Interpret retention curves relative to ACV and customer segment rather than universal consumer averages.

### Directional B2B SaaS 12-Month Benchmarks
| Segment | Good Logo Retention (M12) | Great Logo Retention (M12) | Good NRR (M12) | Great NRR (M12) |
|---|---|---|---|---|
| **SMB / Self-Serve** | 65%–75% | >80% | 90%–100% | >105% |
| **Mid-Market** | 80%–88% | >90% | 105%–115% | >120% |
| **Enterprise** | 90%–95% | >95% | 115%–125% | >130% |

## 3. David Skok — SaaS Cohort Economics & Negative Churn

**Core Premise:** Net negative churn (`NRR > 100%`) compounds cohort revenue even without new logos, but must be audited alongside GRR and Logo Retention:
- **Logo Retention:** `Active Accounts at Month t / Starting Accounts at Month 0`
- **GRR (capped at 100%):** `SUM(LEAST(mrr_t, mrr_0)) / SUM(mrr_0)` (or `(Starting MRR - Churn - Contraction) / Starting MRR`)
- **NRR (uncapped):** `SUM(mrr_t) / SUM(mrr_0)`

## 4. dbt Semantic Layer — Metric Definition Standards

**Core Premise:** Prevent metric drift by locking SQL grain, calendar spine, and edge-case rules in versioned CTEs:
1. **Calendar Spine:** Generate every `(account_id, period_number)` pair or aggregate from a clean monthly MRR snapshot table so zero-MRR churned months are explicit.
2. **Reactivation Rule:** Decide whether returning accounts count in their original cohort (standard for LTV) or start a new cohort.
3. **Dialect Portability:** Use standard ANSI CTEs (`WITH ... SELECT ... FROM ... GROUP BY`) with a single clearly commented `DATE_TRUNC` / `DATEDIFF` expression.

## 5. Worked Hypothetical Example

Suppose **FlowOps** (`example.com`) runs a monthly MRR cohort query for 2025 Q1–Q3:
- **2025-01 Cohort (40 accounts, $20,000 MRR):** M1 Logo 90%, M3 Logo 78%, M6 Logo 75%, M6 GRR 82%, M6 NRR 104%.
- **Segment Split:** Accounts completing the "First Webhook Connected" milestone in Week 1 retain at **88% M6 Logo** vs. **41% M6 Logo** for non-activated accounts.
- **Action:** The curve flattens cleanly after M3 for activated accounts; focus Q1 engineering on reducing webhook setup time from 4 days to <15 minutes.
