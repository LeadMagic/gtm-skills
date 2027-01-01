# Signup Flow CRO — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented conversion optimization and UX research methodologies. Authors and organizations are cited for educational reference only and do not imply endorsement.

## 1. Peep Laja / CXL — Conversion Research & Friction Heuristics

**Core Premise:** Conversion optimization is a research discipline, not a button-color guessing game. Every signup screen is audited against four levers:
1. **Clarity:** Does the user immediately understand what happens after clicking "Create Account" (free vs. 14-day trial, card required or not)?
2. **Friction:** How many fields, clicks, and context switches (e.g., switching to inbox for a 6-digit code) stand between intent and product value?
3. **Anxiety:** Are security, SSO permissions, and cancellation terms explicit next to the submit CTA?
4. **Distraction:** Are navigation links, chat widgets, or secondary CTAs pulling attention away from completion?

## 2. Baymard Institute — Form & Checkout Abandonment Benchmarks

**Core Premise:** Small form-design defects cause disproportionate abandonment:
- **Field Count:** Keep initial signup to 1–2 fields (Email + Password, or Email-only + SSO). Every extra required field drops completion.
- **Inline Validation:** Validate email format and password rules on blur (not on submit, and never while mid-typing).
- **Clear Error Recovery:** Preserve all entered field values on error; never clear the form on a password mismatch.

## 3. Growth.Design & Oli Gardner — Attention Ratio & Post-Click Continuity

| Principle | Anti-Pattern | High-Converting Fix |
|---|---|---|
| **Attention Ratio (Gardner)** | Full site navbar + 6 footer links on `/signup` | 1:1 ratio — logo + signup form + single social proof block |
| **Message Match (Gardner)** | Ad says "Start 14-Day Free Trial", `/signup` says "Request Access" | Mirror exact offer, plan name, and bulleted outcome |
| **Email Verification (Growth.Design)** | Hard block before workspace load | Soft-verify banner inside app; require verification only for team invites/exports |

## 4. Worked Hypothetical Example: B2B Analytics SaaS Signup Audit

**Baseline:** 10,000 `/signup` visitors/mo → 3,400 completed accounts (`34.0%` visitor-to-signup).
- **Biggest Leak:** 38% drop-off at the 6-field "Tell us about your company" step + 22% drop-off at mandatory email verification before dashboard load.
- **Interventions:**
  1. Replace 6-field form with Email + Google/Microsoft SSO (cut 4 fields, enrich via domain).
  2. Defer email verification to an in-app banner for 48 hours.
  3. Add inline password-rule indicators and mobile `autocomplete="email"`.
- **ICE Test #1:** *Google/Microsoft SSO above-the-fold + 1-field email* (`Impact: 9, Confidence: 8, Ease: 8, ICE: 576`) → Primary metric: `Visitor-to-Activated-Workspace %`; Guardrail: `Spam/disposable domain % < 3%`.
