# Brand Kit — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Marty Neumeier's *The Brand Gap*, David Aaker's Brand Identity Model, and April Dunford's *Obviously Awesome*.

## 1. Marty Neumeier — Charismatic Brand & Differentiation

A brand is not a logo—it is a customer's gut feeling about your product. Pass Neumeier's **Onlyness Statement** before designing visual tokens:

> *"Our [product/category] is the ONLY [offering] that [primary differentiator] for [target ICP] in [market/era] who [core urgency]."*

## 2. Visual Identity & Accessibility Thresholds

Every B2B brand kit must ship concrete, machine-usable tokens rather than subjective moodboards:

| Element | Specification Standard | Guardrail |
|---|---|---|
| **Color Palette** | Primary (1), Secondary (1), Neutral scale (5–7), Semantic (Success/Warn/Error) | Text contrast `>= 4.5:1` (WCAG 2.1 AA) for body; `>= 3.0:1` for large headings |
| **Typography** | Max `2` font families (Display/Heading + Body/UI) + Monospace for code/data | Minimum `16px` body size, `1.5` line-height for web readability |
| **Logo Lockups** | Full horizontal, stacked, icon-only mark, monochrome dark & light SVGs | Minimum clearspace = `1x` height of logomark |
| **Verbal Tone (Aaker)** | 3–4 personality traits paired with explicit **"We are X, never Y"** boundaries | Ban vague adjectives ("innovative, seamless, cutting-edge") |

## 3. April Dunford — Positioning-to-Brand Alignment

Visual polish cannot rescue muddled positioning. Lock **Competitive Alternatives -> Unique Attributes -> Value -> Target Customer -> Market Category** before finalizing brand copy, hero visuals, or sales collateral templates.

## Operational Audit & Execution Checklist (`brand-kit`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Marty Neumeier — The Brand Gap** — A brand is the customer's gut feeling; the kit must bridge strategy and execution so every asset produces the same feeling.; **David Aaker — Brand identity model** — Define core and extended brand identity before choosing visuals so design decisions trace back to positioning.; **April Dunford — Obviously Awesome** — Positioning — competitive alternatives, differentiated value, target segment.) and hands off cleanly to `design-system-gtm, graphic-design-gtm, pitch-deck-builder, ui-ux-gtm` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
