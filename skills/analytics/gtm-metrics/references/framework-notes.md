# Gtm Metrics — Framework Notes

Operational reference for `gtm-metrics` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Winning by Design — GTM Index** — 1-10 scoring across 6 models: Revenue Model (how you monetize), Data Model (how you measure), Math Model (unit economics), Operating Model (how you execute), Growth Model (how you acquire), GTM Model (how you go to market). Developed by Dominique Levin and Jacco van der Kooij. The GTM Index is how venture investors assess GTM maturity.
- **Winning by Design — Bowtie Model** — Revenue visualization extending the traditional funnel through retention and expansion. The bowtie measures acquisition, retention, and expansion as a continuous revenue system. Pipeline velocity sits at the neck of the bowtie.
- **David Skok (Matrix Partners) — SaaS Metrics** — Pipeline velocity formula (qualified opportunities × deal size × win rate ÷ sales cycle), CAC payback period as the defining GTM efficiency metric, and the importance of tracking cohort performance over time. Skok's work established the SaaS metrics canon.
- **ChartMogul / Baremetrics / OpenView — SaaS Benchmarks** — Industry-standard benchmarks segmented by ARR range, ACV, and go-to-market motion (product-led vs sales-led). These benchmarks are sourced from ChartMogul's open benchmark dataset (2,000+ SaaS companies), Baremetrics open benchmarks, and OpenView's annual SaaS benchmarks report.
- **SaaS Capital — Annual Survey** — The largest independent survey of private SaaS company metrics. Provides benchmarks for growth rate, churn, CAC payback, and Rule of 40 segmented by company size and growth stage.
- **Meritech Capital — Public SaaS Benchmarks** — ~120 public SaaS companies; implied ARR, Meritech Rule of 40 (growth 3× weighted), public NRR medians, EV/ARR multiples. Use for IPO-track board narratives. Load `references/meritech-saas-benchmarks.md`. Threshold conflicts → `references/benchmark-reconciliation.md`.
- **Dharmesh Shah (HubSpot) — Flywheel metrics** — NRR, advocacy, and referral velocity as flywheel fuel (Delight stage). Inbound pairs with measurable visitor ID; contrast Chris Walker dark social. `references/dharmesh-shah-hubspot-inbound.md`.
- **Force Management — Pod Economics** — Link company-level CAC payback and Magic Number to pod-level cost % of ARR, quota attainment distribution, and rep productivity curves by tenure. Use `references/force-management-playbook.md` when headcount planning informs the metrics dashboard.
- **Henry Schuck (ZoomInfo) — Public-Company GTM Metrics** — Earnings-season discipline: revenue/ARR bridge, adjusted operating margin, NRR/GRR by segment, seat vs consumption mix, S&M efficiency, and GTM operating metrics (speed-to-lead, SQL acceptance, demo yield) reported between quarters. Load `references/public-company-gtm-metrics.md` for board prep checklists and investor slide order.
- **John McMahon — CRO board reporting** — 5-quarter model; **productivity per rep**; **new logos vs expansion** mix; three-view forecast (commit/likely/upside) with MEDDICC proof. RevOps equips CRO for board — headcount, productivity, churn as scaling levers. Canonical → `gtm-leadership/references/cro-enterprise-strategy.md`.
- **Snowflake / Slootman — Consumption metrics** — Revenue recognized on usage, not bookings; track consumption run-rate, capacity reorder, downsell risk when bookings overshoot usage. Pair with Meritech public benchmarks for $100M+ ARR companies.
- **Aneesh Lal (Wishly Group) + Chris Walker — Influencer & dark social measurement** — B2B creator campaigns: per-creator landing pages, ICP engagement scrape, CRM 30-day lookback, self-reported influence on discovery calls. UTMs alone undercount LinkedIn influence. Load `references/b2b-influencer-measurement.md` + `references/chris-walker-mental-models.md`. 90-day program evaluation minimum.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Company context**: Current ARR, growth rate, funding stage (seed, Series A, B, C+, bootstrapped), primary GTM motion (product-led, sales-led, hybrid), average ACV, target customer profile (SMB, mid-market, enterprise).
- 2. **Data access**: Can you provide CRM export (opportunities), financial data (S&M spend), billing data (MRR by customer), and headcount? What time period? (Minimum 12 months.)
- 3. **Metric purpose**: What decision is this analysis informing? (Board meeting, fundraising, operational planning, team restructuring, budget allocation?)
- 4. **Prior metrics**: Have you calculated these metrics before? If yes, what were the values and what methodology was used? This avoids restating conflicting numbers.
- 5. **Segmentation needs**: Do you need metrics segmented by: customer segment, geography, product line, acquisition channel, cohort (vintage)?
- 6. **Benchmark comparison**: Do you want comparison to industry benchmarks? If yes, confirm stage and segment for appropriate benchmark selection.
- **Phase 2: Data Assembly and Validation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Core Metric Stack Calculation**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Winning by Design GTM Index Scoring**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Calculating LTV without gross margin.** Raw-revenue LTV (ARPA ÷ churn) overstates value by 15-30% because it ignores COGS. Contribution-margin LTV is what matters. Investors will recalculate using gross margin — if your number doesn't match, you lose credibility.
2. **Using unloaded CAC.** Including only ad spend or tool costs in CAC while ignoring fully loaded salaries and benefits dramatically understates true acquisition cost. A "CAC" of $500 that should be $2,500 leads to terrible unit economics decisions. Include every dollar spent on acquiring customers.
3. **Mixing monthly and annual metrics.** CAC calculated from quarterly spend but divided by monthly new customers gives nonsensical results. Always align the time periods. Use quarterly or trailing 12-month CAC for stability.
4. **Comparing NRR across different segments.** SMB NRR benchmarks (100%+ good) and enterprise NRR benchmarks (120%+ good) are completely different scales. Comparing an SMB company's NRR to enterprise benchmarks creates false panic or false confidence.
5. **Interpreting Magic Number without considering sales cycle.** If your sales cycle is 6+ months, comparing current quarter ARR to previous quarter S&M spend understates efficiency. The spend from 2-3 quarters ago generated this quarter's ARR. Use lagged Magic Number for enterprise.
6. **Treating Rule of 40 as a precise metric.** Rule of 40 is a heuristic, not a law of physics. A company with 100% growth and -40% margin (score: 60) may be burning unsustainably. A company with 10% growth and 35% margin (score: 45) may be a better long-term business. Always pair Rule of 40 with qualitative assessment.
7. **Reporting metrics without cohort context.** "NRR improved from 95% to 105%" sounds great — unless the improvement is because you stopped acquiring new customers and only retained the best ones. Cohort analysis reveals whether metric improvements reflect genuine business improvement or composition effects.
8. **CRM bookings vs committed MRR.** Pipeline closed-won TCV ≠ board ARR. Prepay cash ≠ net new MRR. Fix: MRR bridge from billing; reconcile to CRM — `references/saas-mrr-accounting-nuances.md`, `references/benchmark-reconciliation.md`.

## Artifact Quality Criteria

- [ ] Are all 6 core metrics calculated using the correct formulas (fully-loaded CAC, contribution-margin LTV)?
- [ ] Are benchmarks appropriate for the company's stage, ACV range, and GTM motion?
- [ ] Is the GTM Index scored with specific evidence for each model score, not just intuition?
- [ ] Are cohort trends included to separate real improvement from period-over-period noise?
- [ ] Does the executive summary read as board-ready (concise, data-backed, insight-driven)?
- [ ] Have data reconciliation checks been performed (CRM matches billing, spend is fully loaded)?
- [ ] Are anomalies flagged and explained (unusual spikes, data gaps, methodological changes)?
- [ ] Would a SaaS investor or board member find this dashboard comprehensive and credible?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/activation-playbook.md` | Domain reference material |
| Deep-dive reference | `references/b2b-influencer-measurement.md` | Domain reference material |
| Deep-dive reference | `references/benchmark-reconciliation.md` | Domain reference material |
| Deep-dive reference | `references/bookings-billings-revenue-matrix.md` | Domain reference material |
| Deep-dive reference | `references/chris-walker-mental-models.md` | Domain reference material |
| Supporting template | `templates/lifecycle-monitoring-dashboard.md` | Supplemental worksheet |
| Supporting template | `templates/stage-health-scorecard.md` | Supplemental worksheet |
