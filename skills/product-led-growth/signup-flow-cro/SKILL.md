---
name: signup-flow-cro
description: >-
  Use when optimizing self-serve B2B SaaS registration and signup conversion
  rates. Produces a step-by-step funnel drop-off audit, field keep/cut/defer
  table, SSO/passwordless auth matrix, card-upfront vs. cardless decision
  framework, and ICE-scored A/B test backlog.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: product-led-growth
  tags: [cro, signup-flow, onboarding, sso, conversion-optimization, plg, ab-testing]
  related_skills: [landing-pages, landing-page-copy, freemium-optimization, a-b-testing, growth-experimentation]
  frameworks:
    - "Peep Laja / CXL — Conversion Research & Friction Heuristics"
    - "Baymard Institute — Form & Checkout Abandonment Benchmarks"
    - "Growth.Design — Interactive Signup UX Teardowns"
    - "Oli Gardner — Message Match & Attention Ratio"
---

# Signup Flow CRO

## Overview

Teams spend millions driving qualified traffic to a landing page, only to lose 40–65% of high-intent visitors inside a clunky registration flow—demanding 9 form fields, forcing email verification before showing the product, hiding SSO buttons below the fold, or asking for a credit card before demonstrating value.

This skill produces a complete registration and self-serve signup conversion rate optimization (CRO) audit and experiment plan—distinct from pre-click `landing-pages` and post-signup `freemium-optimization`—covering a step-by-step funnel drop-off audit, a field keep/cut/defer-to-onboarding table, an SSO/magic-link/passwordless auth matrix, a card-upfront vs. cardless decision framework, mobile and error-state UX fixes, and an ICE-scored A/B test backlog.

## When to Use

- Auditing or redesigning a self-serve SaaS signup, trial start, or account-creation flow
- Diagnosing high drop-off between "Start Free Trial" click and first authenticated product session
- Evaluating SSO (Google/Microsoft/SAML), magic links, passwordless auth, or credit-card-upfront gates
- Building a prioritized A/B testing backlog for signup conversion

Do NOT use for:
- Pre-click marketing landing page hero, copy, or paid-ad message match — use `landing-pages` or `landing-page-copy`
- Post-signup feature gating, paywalls, and free-to-paid upgrade triggers — use `freemium-optimization`

## Authoritative Foundations

- **Peep Laja / CXL — Conversion Research & Friction Heuristics.** Evaluates every signup step across Clarity, Friction, Anxiety, and Distraction, prioritizing quantitative funnel drop-offs alongside session-replay and error-log evidence.
- **Baymard Institute — Form & Checkout Abandonment Benchmarks.** Establishes empirical form UX standards: single-column layouts, inline validation, explicit field labels, minimal optional fields, and clear password requirements upfront.
- **Growth.Design — Interactive Signup UX Teardowns.** Diagnoses micro-friction in SaaS onboarding—delayed email verification loops, dead-end empty states, and missing progressive disclosure during account setup.
- **Oli Gardner — Message Match & Attention Ratio.** Enforces a 1:1 attention ratio on signup screens (strip top nav, footer links, and competing CTAs) and exact headline/value continuity from the referring landing page.

## Step-by-Step Process

### Phase 1: Step-by-Step Funnel Drop-Off Audit
Map every discrete step from CTA click to first authenticated workspace load (`CTA Click` → `Auth Screen` → `Verification / Password` → `Workspace Setup` → `First Session`). Record `Step Visitors`, `Step Conversion %`, `Drop-Off %`, and `Primary Friction Hypothesis`.

### Phase 2: Form Field Keep / Cut / Defer Table
Audit every input field on the signup form. Classify each into:
- **Keep:** Strictly required to create the account (e.g., Work Email).
- **Cut / Enrich:** Replace manual fields (`Company Name`, `Company Size`, `Industry`) with background domain enrichment.
- **Defer to Onboarding:** Move role, use-case, and team-invite prompts *inside* the authenticated product.

### Phase 3: Auth & Card-Gate Architecture
1. **SSO / Magic-Link / Passwordless Matrix:** Evaluate Google OAuth, Microsoft Entra ID, Magic Link, and Email+Password by ICP segment, enterprise IT policy, and expected conversion lift.
2. **Card-Upfront vs. Cardless Decision:** Score `Time-to-Value`, `Support/Compute Cost per Trial`, `Fraud Risk`, and `Trial-to-Paid Benchmark` to select `Opt-In (Cardless)`, `Opt-Out (Card Upfront)`, or `Reverse Trial`.

### Phase 4: Mobile, Error-State UX & ICE-Scored A/B Backlog
Specify concrete fixes for inline validation, password-manager compatibility, and mobile keyboards (`type="email"`, `autocomplete`). Prioritize >=3 A/B experiments scored on **Impact (1–10) × Confidence (1–10) × Ease (1–10)** with hypothesis, primary metric, and guardrail metric.

## Output Format

Deliver a complete CRO specification matching `templates/output-template.md`:
1. Funnel Drop-Off Audit
2. Form Field Keep / Cut / Defer Table
3. Auth & Card-Upfront Decision Matrix
4. Mobile & Error-State UX Fixes
5. ICE-Scored A/B Experiment Backlog (>=3 Tests)
6. Quality Check

## Quality Check

- [ ] Funnel drop-off table quantifies conversion and drop-off across every signup step
- [ ] Every existing form field has a Keep, Cut/Enrich, or Defer-to-Onboarding decision
- [ ] Auth matrix covers SSO/magic-link/passwordless trade-offs and card-upfront decision criteria
- [ ] A/B experiment backlog includes >=3 ICE-scored tests with hypothesis and primary metric

## Common Pitfalls

1. **Forcing hard email verification before letting the user see the app.** Confirm-email walls drop 15–30% of signups to spam folders and tab abandonment. *Fix:* Grant immediate sandbox/session access and verify email asynchronously before external invites/exports.
2. **Asking for Company Size, Role, and Phone on step 1.** Multi-field forms trigger Baymard abandonment. *Fix:* Capture Work Email + SSO on step 1, enrich company attributes via domain, and defer role/use-case to post-auth onboarding.
3. **Leaving full marketing navigation on the `/signup` page.** High attention ratio leaks visitors back to pricing or blog pages. *Fix:* Strip header/footer navigation to achieve a 1:1 attention ratio.

## Execution Artifacts

- `references/framework-notes.md` — Synthesis of CXL heuristics, Baymard form benchmarks, Growth.Design UX teardowns, and Gardner attention ratio
- `templates/output-template.md` — Signup CRO audit and experiment backlog template
- `scripts/check-output.py` — Executable validator enforcing funnel drop-off table, field keep/cut/defer table, auth/card matrix, and >=3 ICE-scored A/B tests

## Related Skills

- **landing-pages**: Pre-click landing page conversion and message match
- **landing-page-copy**: Headline and CTA copy driving traffic into the signup flow
- **freemium-optimization**: Post-signup paywalls, usage limits, and upgrade loops
- **a-b-testing**: Statistical power, sample-size math, and experiment readout hygiene
- **growth-experimentation**: Broader PLG experimentation backlog management
