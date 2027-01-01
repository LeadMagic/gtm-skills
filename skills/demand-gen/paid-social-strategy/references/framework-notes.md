# Paid Social Strategy — Framework Notes

Operational reference for `paid-social-strategy` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

| Authority / Model | Operational Rule | Quantitative Threshold / Trigger |
|---|---|---|
| **Chris Walker — Demand Creation & Paid Social Education** | Optimize for self-reported pipeline and zero-click education rather than gated-ebook CPL | Do not judge thought-leadership or document ads on last-touch form fills; pair with "How did you hear about us?" + ad-influenced opportunity tracking |
| **The B2B Institute (LinkedIn) — 95:5 Rule** | ~95% of category buyers are out of market at any given time; build mental availability before harvesting | Allocate 60–75% of cold budget to problem/insight education and 25–40% to in-market capture/retargeting |
| **LinkedIn Marketing Solutions — Targeting & Ad Best Practices** | Anchor cold targeting on verified company lists + seniority/function; refresh before frequency fatigue | Keep cold audience size 50,000–300,000 members; rotate creative when 30-day frequency exceeds 3.5x or CTR drops >25% |

## Phase Decision Gates & Thresholds

1. **Phase 1 — Platform Selection:**
   - **LinkedIn:** Default primary channel for B2B with $10K+ ACV. Expect $5–$15 CPL on Lead Gen Forms and higher CPMs ($40–$90), justified by title/company precision.
   - **Meta (FB/IG):** Use primarily for B2B retargeting (website visitors, video viewers, engagers) at lower CPMs ($8–$20); avoid broad cold B2B prospecting unless ACV < $5K or creative is broad-appeal.
   - **TikTok / Reddit / YouTube:** Treat as experimental (<20% of budget; $500–$1,500 initial test cap) until cost-per-qualified-opportunity matches or beats LinkedIn.
2. **Phase 2 — Audience Architecture & Exclusions:**
   - Separate **Cold** (ICP list + function/seniority, excluding customers, employees, competitors, and 90-day website visitors), **Warm** (7/14/30/90-day site visitors, 50%+ video viewers, doc-ad engagers), and **Hot** (pricing/demo page visitors excluding closed-won/open-opp).
   - Validate minimum pool sizes and cross-window exclusions using `scripts/retargeting-window-planner.py` against `assets/retargeting-pool-matrix.csv`.
3. **Phase 3 — Creative Strategy:**
   - Run 3–5 distinct creative angles per ad group (thought leadership / document ad, customer proof video/quote, 30–60s product walkthrough, live event/webinar).
   - Require >=500–1,000 impressions per variant before declaring a winner or pausing underperformers.
4. **Phase 4 — Budget & Bidding:**
   - Minimum viable test: $3,000–$5,000/month per active platform; 80% proven campaigns / 20% structured creative & audience tests; 15–25% dedicated to retargeting.
   - Kill or restructure any campaign whose CPL or cost-per-engaged-account exceeds 2x target after 500+ impressions (or 14 days with zero pipeline signals).
5. **Phase 5 — Pipeline Measurement:**
   - Track pipeline generated (opps from ad-influenced accounts), pipeline influenced, cost per opportunity (total spend / opps), cost per closed-won, and self-reported attribution share.

## Common Pitfalls to Prevent

1. **Optimizing for cheap clicks or gated-PDF CPLs:** Low-intent clicks and junk leads inflate MQLs while starving pipeline. Fix: measure cost per SQL/opportunity and self-reported attribution.
2. **Retargeting pools below platform minimums:** Launching 7-day Meta/LinkedIn retargeting with <300–1,000 matched users causes delivery stall or extreme frequency (>8x/week). Fix: validate pool sizes and window roll-ups with `scripts/retargeting-window-planner.py`.
3. **Mixing cold and warm audiences without exclusions:** Causes double-spending and message mismatch. Fix: enforce strict negative audience exclusions across Cold → Warm → Hot tiers.

## Artifact Quality Criteria

- [ ] Platform mix justified by ACV, buyer persona, and minimum monthly test budget ($3K–$5K/platform)
- [ ] Audience tiers (Cold / Warm / Hot / ABM) specify inclusion rules, minimum pool sizes, and negative exclusions
- [ ] Creative matrix maps at least 3 distinct formats/angles to funnel stage with refresh triggers
- [ ] Budget split enforces 80/20 test discipline, 15–25% retargeting allocation, and explicit kill thresholds
- [ ] Measurement plan tracks cost per opportunity, pipeline influenced, and self-reported attribution

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Plan retargeting pools | `scripts/retargeting-window-planner.py` | Validate 7/14/30/90-day pool minimums, overlap, and weekly frequency against `assets/retargeting-pool-matrix.csv` |
| Pool matrix fixture | `assets/retargeting-pool-matrix.csv` | Sample 7/14/30/90-day retargeting pool configuration matrix |
| Deep-dive reference | `references/chris-walker-mental-models.md` | Demand creation and dark social attribution models |
