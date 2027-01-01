# Reddit GTM — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of public Reddit Moderator Code of Conduct standards, zero-click practitioner content principles, and dark-social attribution practices.

## 1. Subreddit Vetting Rubric & Classification Thresholds

Every candidate subreddit is scored across four weighted inputs before any team member posts:

| Dimension | Weight | Scale | Definition |
|---|---|---|---|
| **ICP Density** | 35% | 1–5 | Share of weekly posts authored by target buyers or practitioners |
| **Weekly Active Problem Threads** | 25% | Normalized 1–5 | `>=15/wk` = 5, `10–14` = 4, `5–9` = 3, `2–4` = 2, `<2` = 1 |
| **Mod Self-Promo Tolerance** | 20% | 1–5 (inverted friction) | `5 - (friction_score - 1)` where friction 1 = open/flair-friendly, 5 = instant-ban on brand mentions |
| **LLM Citation Visibility** | 20% | 1–5 | Frequency of subreddit threads ranking in top-10 SERPs or AI answer citations for category queries |

### Composite Fit Score & Tiering

\[
\text{Fit Score} = 0.35(\text{ICP}) + 0.25(\text{Volume}) + 0.20(\text{Tolerance}) + 0.20(\text{Citation})
\]

| Classification | Fit Score Threshold | Hard Override Rules | Operating Posture |
|---|---|---|---|
| **Go** | `>= 3.60` | `ICP >= 3` and `Mod Friction <= 4` | Active weekly practitioner participation (9:1 ratio) |
| **Caution** | `2.60 – 3.59` | Or `Mod Friction == 5` with `ICP >= 4` | Read-only listening + zero-link purely educational replies only |
| **Skip** | `< 2.60` | Or `ICP <= 2` | Do not invest operator hours; monitor passively via alerts only |

## 2. Transparent Identity & Anti-Astroturfing Policy

Reddit's Moderator Code of Conduct (Rule 3 & Rule 4) and sitewide Terms of Service strictly prohibit coordinated inauthentic behavior:

| Practice | Status | Rationale & Enforcement |
|---|---|---|
| Named employee account (`u/name_company`) or personal account with bio disclosure | **Required** | Builds durable practitioner credibility; survives moderator scrutiny |
| Mandatory inline disclosure (`"Disclosure: I work on X"`) when mentioning own product | **Required** | Prevents community backlash and mod removals |
| Including 2+ genuine non-affiliated alternatives in comparison replies | **Required** | Signals objectivity; increases thread upvote durability |
| Sockpuppets, burner accounts, aged-account purchases | **Strictly Prohibited** | Triggers domain-wide spam blacklists and permanent bans |
| Coordinated internal upvoting ("upvote brigades" in Slack) | **Strictly Prohibited** | Detected by Reddit vote-fuzzing/anti-manipulation systems |
| Ban evasion via alt accounts | **Strictly Prohibited** | Escalates subreddit ban to sitewide account/IP suspension |

## 3. 9:1 Value Cadence & Zero-Click Answer Architecture

- **9:1 Rule:** Minimum 9 product-agnostic, high-utility comments or original teardowns for every 1 comment that references your product (even with disclosure).
- **Zero-Click Standard:** Never reply with *"Check out our blog post at [link]"*. Write the full diagnostic, SQL/config snippet, or decision checklist directly in the Reddit comment body.
- **LLM Citation Optimization:** AI answer engines weight Reddit comments with high specificity, clear headings/bullets, concrete tradeoffs, and sustained community upvotes. Cross-reference target queries using `ai-visibility-audit` and `citation-harvesting`.

## 4. Brand-Mention Triage & De-Escalation SLA

| Severity | Trigger | Response SLA | Required Action |
|---|---|---|---|
| **P1 — Critical** | Outage, data loss, security, billing dispute | `< 2 hours` | Publicly acknowledge, share status/support channel, follow up with root-cause summary |
| **P2 — Friction** | Pricing complaint, missing feature, onboarding bug | `< 24 hours` | Validate frustration, state exact current capability/workaround, never argue defensively |
| **P3 — Evaluation** | `"X vs Y"`, `"Anyone tried X?"` | `< 24 hours` | Disclose role, share objective fit/non-fit criteria, name competitors fairly |
| **P4 — Organic Praise / Noise** | Positive user recommendation | `48 hours` (optional) | Thank briefly if appropriate; never astroturf follow-up praise |

## 5. Self-Reported Attribution & Measurement

Because 70%+ of B2B Reddit buyers lurk without clicking tracked links (and many subreddits strip UTM parameters):
1. Capture `"How did you hear about us?"` as a required open-text or structured field on demo/trial forms.
2. Track **Reddit-attributed pipeline ($)** alongside **branded search impression lift** and **AI citation share** on target comparison queries.
3. Audit attribution monthly by comparing self-reported Reddit volume against weekly thread participation volume.
