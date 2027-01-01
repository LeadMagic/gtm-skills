# Design System for GTM — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Brad Frost's Atomic Design, the W3C Design Tokens Community Group specification, Nathan Curtis's EightShapes documentation model, and Dan Mall's *Design That Scales*.

## 1. Brad Frost — Atomic Design Hierarchy for GTM Surfaces

Structure marketing sites, product-led onboarding, and sales collateral from composable primitives:

| Level | GTM Examples | Governance Rule |
|---|---|---|
| **Atoms** | Color tokens, typography scale, spacing (`4px/8px` grid), buttons, badges | Defined once in W3C JSON tokens; zero hardcoded hex values |
| **Molecules** | Email capture form, pricing tier header, testimonial card, metric callout | Responsive at `320px`, `768px`, `1280px+` |
| **Organisms** | Hero + CTA block, 3-tier pricing table, interactive ROI calculator, nav bar | Built strictly from Atoms & Molecules |
| **Templates / Pages** | Landing page, comparison page, case study, one-pager | Maximum `2` primary CTA variants per page |

## 2. W3C Design Tokens & Naming Convention

Use semantic three-tier token naming (`primitive -> semantic -> component`) so rebrands or dark-mode themes require zero component rewrites:
- **Primitive:** `color.blue.600 = #2563EB`
- **Semantic:** `color.action.primary = {color.blue.600}`
- **Component:** `button.primary.bg = {color.action.primary}`

## 3. Nathan Curtis & Dan Mall — Adoption & Accessibility Gates

- **Component Documentation:** Every component ships with **Do / Don't** usage examples, keyboard-focus states, and `>= 4.5:1` WCAG AA contrast verification.
- **Anti-Pattern:** Building a 120-component Figma library before shipping 3 real landing pages. Start with the **20% of components** that power 80% of GTM pages (`Hero`, `Logo Strip`, `Feature Grid`, `Pricing Table`, `CTA Banner`, `Form`).

## Operational Audit & Execution Checklist (`design-system-gtm`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Brad Frost — Atomic Design** — Build from tokens and atoms up to templates so every one-pager, deck, and email stays consistent.; **W3C Design Tokens Community Group — Format spec** — Store color, type, and spacing as named tokens in a portable format that agents and tools can read.; **Nathan Curtis (EightShapes) — Design system documentation** — Document each component's purpose, usage rules, and do/don't examples, not just its appearance.) and hands off cleanly to `ui-ux-gtm, landing-pages, brand-kit` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
