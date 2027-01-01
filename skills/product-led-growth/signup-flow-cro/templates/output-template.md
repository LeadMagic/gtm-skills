# Signup Flow CRO Audit & Experiment Plan: [Product / Company Name]

**Owner (DRI):** [Name, Role]
**Baseline Visitor-to-Signup Rate:** [X.X%]
**Target Visitor-to-Signup Rate:** [Y.Y%]
**Audit Date:** [YYYY-MM-DD]

## Funnel Drop-Off Audit

| Step # | Screen / Step Name | Monthly Volume | Step Conversion % | Drop-Off % | Primary Friction Hypothesis |
|---|---|---|---|---|---|
| 1 | [CTA Click → /signup Load] | [Volume] | [X%] | [Y%] | [Hypothesis] |
| 2 | [Email / Auth Submission] | [Volume] | [X%] | [Y%] | [Hypothesis] |
| 3 | [Email Verification / Password] | [Volume] | [X%] | [Y%] | [Hypothesis] |
| 4 | [Workspace Setup → First Session] | [Volume] | [X%] | [Y%] | [Hypothesis] |

## Form Field Keep / Cut / Defer Table

| Current Field | Required Today? | Decision | Rationale / Replacement |
|---|---|---|---|
| [Work Email] | [Yes] | [Keep] | [Primary identifier + domain enrichment key] |
| [Full Name] | [Yes] | [Defer / Keep] | [Rationale] |
| [Company Name / Size] | [Yes] | [Cut / Enrich] | [Auto-enrich from corporate email domain] |
| [Phone Number] | [Yes] | [Cut] | [High anxiety on self-serve signup; capture later if enterprise] |
| [Role / Use Case] | [Yes] | [Defer to Onboarding] | [Move inside authenticated workspace] |

## Auth & Card-Upfront Decision Matrix

### Authentication Options
| Auth Method | ICP Fit | Expected Friction Impact | Security / IT Notes | Recommendation |
|---|---|---|---|---|
| Google / Microsoft SSO | [High for B2B SaaS] | [-25% auth drop-off] | [Auto-verifies email; check Entra ID consent] | [Ship above the fold] |
| Magic Link / Passwordless | [Medium-High] | [Removes password fatigue] | [Requires fast inbox switch; risk of corporate link scanners] | [Optional secondary] |
| Email + Password | [Universal fallback] | [Baseline] | [Enforce password-manager autocomplete] | [Keep as fallback] |

### Card-Upfront vs. Cardless Policy
- **Selected Model:** [Cardless Free Trial / Reverse Trial / Card-Upfront]
- **Decision Rationale:** [TTV, COGS/fraud exposure, and trial-to-paid math]

## Mobile & Error-State UX Fixes

1. **Inline Validation & State Preservation:** [e.g., Validate email on blur; preserve input on error]
2. **Mobile Input Hygiene:** [e.g., `type="email"`, `inputmode="email"`, `autocomplete="username"`]
3. **Attention Ratio (1:1):** [e.g., Strip top nav, footer, and secondary links on `/signup`]

## ICE-Scored A/B Experiment Backlog

| Test ID | Hypothesis | Primary Metric | Guardrail Metric | Impact (1-10) | Confidence (1-10) | Ease (1-10) | ICE Score |
|---|---|---|---|---|---|---|---|
| EXP-01 | [If we..., then... because...] | [Signup CR %] | [Activation % / Spam %] | [8] | [8] | [7] | [448] |
| EXP-02 | [If we..., then... because...] | [Signup CR %] | [Activation %] | [7] | [8] | [8] | [448] |
| EXP-03 | [If we..., then... because...] | [Signup CR %] | [Trial-to-Paid %] | [7] | [7] | [6] | [294] |

## Quality Check

- [ ] Funnel drop-off table quantifies step conversion and drop-off percentages
- [ ] Every signup form field has a Keep, Cut/Enrich, or Defer-to-Onboarding decision
- [ ] Auth matrix covers SSO, magic link/passwordless, and card-upfront decision rationale
- [ ] At least 3 ICE-scored A/B experiments specify hypothesis, primary metric, and guardrail
