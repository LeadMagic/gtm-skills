# Ad Creative Strategy — Framework Notes

Reference index for `SKILL.md`. Apply named frameworks to justify recommendations.

## Primary Frameworks

- **The B2B Institute (LinkedIn) — 95:5 rule** — Only about 5% of B2B buyers are in market at any time, so creative must build memory with the other 95% as well as convert the 5%.
- **Meta — Dynamic creative testing** — Let the platform rotate headlines, images, and copy variants, then promote winners into fixed ads; test one variable family at a time.
- **LinkedIn Marketing Solutions — Ad creative best practices** — Follow format specs, lead with the value in the first line, and refresh creative before frequency-driven fatigue sets in.
- **Ann Handley — Everybody Writes** — Write ad copy that is specific, human, and about one idea; cut anything the buyer would skim past.

## Authoritative foundations

- **Meta Creative Testing Framework** — Meta's structured approach to creative testing: test one variable at a time (hook, visual, CTA), run 3-5 variants minimum, 7-14 day test window, kill underperformers, iterate winners. Creative is the highest-leverage variable in paid performance.
- **ARC Ads Creative Methodology** — The Analyze-Research-Create framework for ad creative development. Analyze performance data to identify what's working. Research audience reactions and competitor patterns. Create against a brief, not intuition.
- **Ann Handley — Everybody Writes** — Writing quality matters in ad creative as much as visuals. Handley's principles: write for one person, use specific language over clever language, and remove every word that doesn't earn its place.

## Process phases

- **Phase 1: Platform Audit** — Inventory active ad platforms, document current creative formats and performance by platform
- **Phase 2: Testing Plan** — Define test variables, sample sizes, duration, and success metrics per platform
- **Phase 3: Creative Production** — AI-augmented workflow for generating 10-20 testable variants per week
- **Phase 4: Fatigue Management** — Monitor frequency, rotate creative every 2-3 weeks, maintain 3-5 active variants per ad set

## Agent routing

| Question          | Action                             |
| ----------------- | ---------------------------------- |
| Full process      | Follow `SKILL.md` step-by-step     |
| Build deliverable | Use `templates/output-template.md` |
| Validate output   | Run `scripts/check-output.py`      |
| Detect fatigue    | Run `scripts/creative-fatigue-analyzer.py assets/ad-creative-test-log.csv` |
