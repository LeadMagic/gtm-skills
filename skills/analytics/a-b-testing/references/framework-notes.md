# A B Testing — Framework Notes

Operational reference for `a-b-testing` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

This skill draws from the following established methodologies:
- **Sean Ellis (GrowthHackers) — Experimentation System** — High-tempo testing framework: at least one test per week, backlog-driven, hypothesis-first. Ellis's work at Dropbox, Eventbrite, and LogMeIn established the growth experimentation discipline. The core principle: testing velocity matters more than test size. Two tests per week with 100 sample size beats one test per month with 10,000.
- **GrowthHackers ICE Scoring Model** — Impact, Confidence, Ease framework for test prioritization. Each test idea scored 1-10 on three dimensions. ICE ensures you test the most valuable ideas first, not the most interesting ones.
- **PIE Framework** (WiderFunnel/Chris Goward) — Potential, Importance, Ease. Alternative to ICE for companies further along the optimization maturity curve. PIE weights strategic importance higher than ICE which weights ease.
- **Optimizely / VWO — Statistical Engine** — Sequential testing, false discovery rate control, and multi-arm bandit approaches. Modern experimentation platforms have moved beyond simple t-tests. This skill applies these principles without requiring those specific platforms.
- **Ron Kohavi (Microsoft/Airbnb) — Trustworthy Online Controlled Experiments** — The definitive academic work on A/B testing at scale. Kohavi's rules: never stop a test early based on "significance," always pre-register hypotheses and metrics, segment results by new vs returning users.

## Process & Threshold Guardrails

- **Phase 1: Intake**: Follow the phase sequence and verify inputs before advancing.
- 1. **What are you testing?** Subject line, email body copy, CTA, send time, sender name, personalization level, sequence structure, channel, offer, landing page, or other.
- 2. **What is the current baseline?** Current metric value for the element being tested (e.g., current reply rate is 2.1%).
- 3. **What is the minimum detectable effect?** What improvement would be practically meaningful? (e.g., "We want to detect a 30% relative improvement from 2.1% to 2.7%")
- 4. **What is your primary success metric?** What metric determines if the test wins? Must be a downstream metric (reply rate, meeting rate, conversion rate), not a vanity metric (open rate).
- 5. **What is your current sending volume?** How many emails per day/week can you allocate to this test?
- 6. **What is the test duration constraint?** How long can the test run? (1 week? 2 weeks? 4 weeks?)
- 7. **What are the risk constraints?** Is there a maximum acceptable performance drop? (e.g., "We can tolerate up to a 20% decrease in reply rate")
- **Phase 2: Experiment Design**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Test Execution**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Peeking and early stopping.** This is the most common and most damaging A/B testing error. Checking results daily and stopping when they "look significant" inflates false positive rates from 5% to 25-30%. Set a fixed end date and DO NOT look at primary metric results until it arrives. The math of statistical tests assumes a fixed sample size — peeking violates this assumption.
2. **Testing for statistical significance on vanity metrics.** A subject line test that produces a statistically significant 15% open rate improvement but zero change in reply rate is a bad test. You optimized a metric that doesn't drive revenue. Always designate a downstream metric (reply rate, meeting rate, conversion) as the primary metric and optimize for that.
3. **Insufficient sample size.** Running a test with 100 sends per variant when you need 2,000 to detect the expected effect. Results will be noisy and misleading. If you cannot achieve the required sample size, either increase the MDE (test bigger changes), reduce variants, or don't run the test. A decision made on insufficient data is worse than no decision.
4. **No control group.** Testing Variant A vs Variant B without a control tells you which is relatively better but not whether either is better than what you're currently doing. Both could be worse than the baseline. Always include a control.
5. **Multiple comparisons without correction.** Running a test with 5 variants and declaring significance whenever any variant's p < 0.05 gives a ~23% chance of at least one false positive. Apply Bonferroni correction (divide significance threshold by number of comparisons) or use a different framework (ANOVA for 3+ variants).
6. **Confusing statistical significance with practical significance.** With large enough sample sizes, even trivial differences become statistically significant. A 0.1% improvement in reply rate with p < 0.001 is statistically significant but practically useless. Always ask: "Is the effect size large enough to justify the change?"
7. **Not segmenting results.** A variant that wins overall might be losing in your highest-value segment. An overall "win" of +10% enterprise reply rate vs -5% SMB reply rate might be a net negative for enterprise-focused companies. Always segment by at least ICP tier and persona.
8. **Running tests without a hypothesis.** "Let's just test some different subject lines and see what happens" is experimentation theater, not experimentation. Every test needs a hypothesis grounded in a behavioral rationale. Test results should update your understanding, not just tell you which random variant happened to win.

## Artifact Quality Criteria

- [ ] Is every test documented with a formal hypothesis in if-then-because format?
- [ ] Has power analysis confirmed the required sample size is achievable?
- [ ] Are primary metrics downstream (reply rate, meeting rate), not vanity (open rate)?
- [ ] Is the test duration fixed in advance with no early stopping (except harm detection)?
- [ ] Are statistical tests correctly applied (chi-square for proportions, t-test for continuous)?
- [ ] Has practical significance been assessed separately from statistical significance?
- [ ] Is segment analysis included to prevent masking effects?
- [ ] Are negative/null results being documented, not discarded?
- [ ] Would a growth experimentation specialist approve the methodology?

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
