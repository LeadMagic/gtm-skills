# Campaign Analytics — Framework Notes

Operational reference for `campaign-analytics` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Winning by Design — Bowtie Model** — Revenue visualization that extends beyond the funnel through retention and expansion. Campaign analytics map to the acquisition side of the bowtie: awareness → engagement → opportunity → close. Each transition has measurable conversion rates that this skill diagnoses.
- **Winning by Design — GTM Index** — 1-10 scoring across 6 models (Revenue, Data, Math, Operating, Growth, GTM). The Data model specifically governs measurement discipline. Campaign analytics without reliable data architecture produces misleading conclusions. This skill applies Data Model scoring to campaign measurement infrastructure.
- **David Skok — SaaS Metrics** — Pipeline velocity and conversion rate analysis. Skok's work on understanding sales funnel dynamics through cohort analysis informs the layer-by-layer diagnostic approach. Campaigns produce cohorts; comparing cohort performance reveals what's changing over time.
- **Gartner/CEB — Challenger Sale** — Insight-led selling. Campaign effectiveness correlates with the quality of commercial insight delivered. This skill's copy extraction module evaluates whether winning messages teach, tailor, and take control versus simply pitching.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **Campaign scope**: Which campaigns, sequences, or time periods should be analyzed? Define start and end dates.
- 2. **Data sources**: Where is campaign data stored? (Smartlead, Instantly, CRM, spreadsheet?) Request export or access.
- 3. **Goals**: What were the campaign objectives? (Meetings booked, pipeline generated, revenue closed?) What targets were set?
- 4. **Segments**: Were there audience segments, ICP tiers, or personas targeted? List them for cohort analysis.
- 5. **Variants tested**: Were A/B tests run? If so, what was varied (subject lines, copy, offer, timing, channel)?
- 6. **Budget context**: Total spend including tools, data enrichment, and team time. Needed for cost-per-meeting and ROI calculations.
- 7. **Benchmark context**: Company stage (seed, Series A, growth), ACV range, ICP type (SMB, mid-market, enterprise), and industry vertical for appropriate benchmark selection.
- **Phase 2: Data Assembly**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: 6-Layer Diagnostic Stack**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Skipping Layer 1 diagnosis.** The most common mistake: jumping to copy fixes when deliverability is the real problem. Always start at Layer 1. If delivery rate is below 95%, nothing you do to copy matters until that's fixed. You can have the world's best email — if it lands in spam, nobody reads it.
2. **Over-indexing on open rates.** Open rates are a proxy for subject line effectiveness and sender reputation, not campaign success. A campaign with 80% open rate and 0% reply rate is failing. Optimize for reply rate, meeting rate, and pipeline — the metrics that generate revenue. Open rates matter only as a diagnostic signal.
3. **Ignoring statistical significance.** Comparing two variants where one got 3 replies from 200 sends and another got 2 replies from 200 sends is noise, not signal. Minimum 200 sends per variant before drawing conclusions. Use chi-square or Fisher's exact test to confirm significance at p < 0.05.
4. **Benchmarking without context.** Comparing SMB outbound reply rates to enterprise benchmarks (or vice versa) produces misleading conclusions. Always match benchmarks to ACV range, buyer persona seniority, and channel. A 2% reply rate to C-level enterprise prospects can be excellent; a 2% reply rate to SMB managers is poor.
5. **Treating metrics as independent.** Open rate, reply rate, and meeting rate are a chain. Improving open rates through clickbait subject lines often reduces reply rates because the email content doesn't match expectations. Optimize holistically — the combination that produces the highest meeting rate, not the highest individual metric.
6. **Optimizing for the wrong time horizon.** Campaign performance varies seasonally (Q4 holidays, summer slowdown, end-of-quarter urgency). Comparing week-over-week without accounting for seasonal patterns leads to false signals. Use 4-week rolling averages and compare to same-period-last-year where data exists.
7. **Neglecting reply sentiment analysis.** Counting replies without reading them is dangerous. A campaign generating 5% reply rate where 80% of replies are "unsubscribe" or "wrong person" is worse than a 1% reply rate with 100% positive sentiment. Always categorize replies: positive (interested), neutral (info request, not now), negative (unsubscribe, wrong person, complaint).

## Artifact Quality Criteria

- [ ] Has each of the 6 layers been explicitly diagnosed with pass/warn/fail status?
- [ ] Are all failing metrics traced to a root cause via the decision tree (not just "improve X")?
- [ ] Are benchmark comparisons contextual (stage, segment, ACV) rather than generic industry averages?
- [ ] Is the optimization roadmap prioritized by estimated revenue impact, not by metric severity?
- [ ] Are copy recommendations derived from statistical comparisons of actual variants, not opinion?
- [ ] Does each recommendation include a modeled expected impact with specific numbers?
- [ ] Are deliverables (diagnostic report, copy playbook, optimization roadmap) all present?
- [ ] Would a demand generation leader at a Series B SaaS company find this analysis actionable?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
