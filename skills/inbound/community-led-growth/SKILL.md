---
name: community-led-growth
description: >-
  Use when designing an owned B2B peer community (Slack, Circle, Discord) or
  structuring non-extractive community-to-pipeline architecture, member
  onboarding loops, ambassador tiers, and cohort pipeline/retention attribution.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: inbound
  tags: [community-led-growth, clg, owned-community, ambassador-program, attribution]
  related_skills: [reddit-gtm, customer-marketing, renewal-and-ndr-management]
  frameworks:
    - "David Spinks — SPACES Model (Support, Product, Acquisition, Contribution, Engagement, Success)"
    - "CMX / Bevy — Community-Led Growth & Orbit Model (Gravity, Reach, Love)"
    - "Common Room — Community-Qualified Leads (CQLs) & Dark-Funnel Attribution"
---

# Community-Led Growth (CLG)

## Overview

Most B2B communities fail because companies launch a Slack or Circle workspace, dump prospects and customers into `#general`, and treat the space as a disguised outbound broadcast channel. Members mute notifications within two weeks and pipeline never materializes.

This skill designs a non-extractive Community-Led Growth (CLG) architecture: deciding between **owned peer communities** (Slack/Circle/Discord) and **rented external forums**, building consent-first community-to-pipeline handoffs, engineering 7-day member onboarding and activation loops, structuring ambassador tiers, mining member discourse into product and messaging, and measuring sourced/influenced pipeline plus retention delta.

## When to Use

- User asks to "build a B2B community", "launch a Slack or Circle community", or "measure community ROI and pipeline"
- User needs a member onboarding loop, ambassador/champion tiering, or community charter
- User wants to connect community engagement signals (CQLs) to sales without spamming members
- User needs to separate owned-community investment from rented channels (Reddit, LinkedIn Groups)

Do NOT use for:
- Participating in existing external subreddits — use `reddit-gtm`
- Customer-only case studies, reference pools, or CABs — use `customer-marketing`
- Paying cash commissions to third-party creators/affiliates — use `affiliate-program-gtm`

## Authoritative Foundations

- **David Spinks — SPACES Model.** Maps community value to six concrete business outcomes: Support (ticket deflection), Product (ideation/beta feedback), Acquisition (CQLs/word of mouth), Contribution (member-generated templates), Engagement (retention), and Success (onboarding/adoption).
- **Orbit Model (Patrick Woods / Josh D'Arcy).** Segments members by Gravity (love/engagement), Reach (external influence), and Orbit level (1 = Ambassadors/Core -> 4 = Observers) so programming matches member intent.
- **Common Room — Consent-First Community-Qualified Leads (CQLs).** Separates public/community help from commercial outreach by requiring explicit opt-in or intent thresholds before sales follow-up.

## Step-by-Step Process

### Phase 1: Owned vs. Rented Community Architecture

Decide where peer discourse belongs before provisioning tools:
- **Owned Community (Slack / Circle / Discord):** Best when practitioners share workflows, templates, and peer benchmarks continuously (requires >=1 dedicated community manager and >=30 active founding members).
- **Rented Channels (Reddit, LinkedIn, GitHub Discussions):** Best for top-of-funnel discovery and LLM citation capture where you do not own member identity.
- Define the **SPACES primary & secondary objective** (never try to optimize all 6 simultaneously in Year 1).

### Phase 2: Consent-First Community-to-Pipeline Architecture

Protect member trust with hard sales boundaries:
- **Zero Cold-DM Rule:** Sales reps never cold-DM members based solely on joining the community.
- **CQL Trigger + Consent Gate:** Only route to AE/SDR when a member hits an explicit hand-raise (e.g., `/demo`, pricing question, or opt-in concierge channel) or crosses a documented multi-signal threshold with opt-in consent.

### Phase 3: Member Onboarding & 7-Day Activation Loops

Define the exact **Activation Definition** (e.g., completed profile + 1 intro post + 1 peer reply or resource download within 14 days):
- **Day 0:** Automated welcome DM + 1-click role/topic selection + `templates/community-charter-template.md` rules.
- **Day 2:** Prompted introduction in `#introductions` with a low-friction template.
- **Day 5–7:** Nudge to a high-signal weekly ritual (Office Hours, Teardown Tuesday, or Peer Benchmark thread).

### Phase 4: Ambassador Tiers & Discourse Mining

- **3-Tier Advocacy Ladder:** Observer (Orbit 4) -> Regular Contributor (Orbit 2–3) -> Founding Ambassador / Champion (Orbit 1: early product access, co-marketing, speaker slots—no pay-to-praise).
- **Discourse Mining Loop:** Weekly tagging of top 5 member pain points, exact buyer language, and feature requests fed directly into Product and Product Marketing.

### Phase 5: Pipeline & Retention Attribution

Run `scripts/community-pipeline-attribution.py` on cohort data to reconcile:
- **Activation Rate %** (`activated / total_members`)
- **Sourced Pipeline ($)** vs. **Influenced Pipeline ($)** (strictly separated; never double-counted)
- **Self-Reported Attribution** (`"How did you hear about us?"`)
- **Retention Delta (pp):** 90-day / 12-month retention of community-active accounts vs. non-community baseline.

## Output Format

Deliver a structured markdown plan matching `templates/output-template.md`:
1. Owned vs. Rented Community Strategy & SPACES Objective
2. Consent-First Community-to-Pipeline & CQL Policy
3. Member Onboarding & Activation Loop
4. Ambassador Tiers & Discourse Mining Cadence
5. Pipeline & Retention Attribution Model
6. Quality Check

## Quality Check

- [ ] Primary SPACES objective and owned-vs-rented boundary explicitly defined
- [ ] Consent-first CQL rules explicitly prohibit unsolicited sales cold-DMing
- [ ] Numeric activation definition and 7-day onboarding loop documented
- [ ] Sourced vs. influenced pipeline and retention delta tracked without double-counting
- [ ] Paired community charter (`templates/community-charter-template.md`) referenced

## Common Pitfalls

1. **Letting SDRs scrape the member list for outbound.** Destroys peer trust overnight. *Fix:* Enforce a strict zero cold-DM rule and consent-gated CQL routing.
2. **Inflating ROI by counting every customer deal as "community-sourced".** CFOs reject blended numbers. *Fix:* Separate sourced (first-touch/self-reported) from influenced pipeline and report retention delta separately.
3. **Launching with 20 empty channels.** *Fix:* Start with 4–5 high-signal channels until weekly active contributors exceed 50.

## Execution Artifacts

- `references/framework-notes.md` — SPACES, Orbit Model, CQL consent thresholds, and retention delta math
- `templates/output-template.md` — Complete CLG blueprint template
- `scripts/check-output.py` — Tier-2 deliverable validator
- `templates/community-charter-template.md` — Member-facing code of conduct and sales-boundary charter
- `assets/community-health-scorecard.csv` — Sample cohort member activity & pipeline CSV
- `scripts/community-pipeline-attribution.py` — Deterministic CLI calculator for activation, sourced/influenced pipeline, and retention delta
- `scripts/fixtures/fail-blended-attribution.md` — Supporting execution artifact
- `scripts/fixtures/fail-extractive-cold-dm.md` — Supporting execution artifact
- `scripts/fixtures/fail-hollow-skeleton.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-sections.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact

## Related Skills

- **reddit-gtm**: Ethical participation in rented external Reddit communities
- **customer-marketing**: Customer advocacy, CABs, and reference programs
- **renewal-and-ndr-management**: Linking community engagement to net dollar retention
