# UI/UX for GTM — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Nielsen Norman Group Usability Heuristics, Baymard Institute Form UX, Steve Krug's *Don't Make Me Think*, GoodUI conversion patterns, WCAG 2.1 AA, and Luke Wroblewski's Mobile-First Form Design.

## 1. Baymard & Luke Wroblewski — High-Converting Form & Demo UX

Every unnecessary form field drops B2B conversion by `4% – 10%`:

| Element | Standard Guideline | Target Threshold |
|---|---|---|---|
| **Form Field Count** | Ask only what is needed to route (`Work Email` + optional `Company` / `How did you hear?`) | `<= 4` visible fields (enrich firmographics server-side) |
| **Label & Error Placement** | Top-aligned labels (`14–16px`), inline validation on blur (never on keystroke) | Zero placeholder-only labels |
| **Single-Column Layout** | Strict single-column form flow | `>= 44x44px` tap targets on mobile |
| **Self-Reported Attribution** | Optional or required single-line `"How did you hear about us?"` | Capture dark-social channels without multi-select clutter |

## 2. Steve Krug & GoodUI — Above-the-Fold Clarity & Conversion

- **5-Second Trunk Test:** A first-time visitor must immediately answer *Who is this for? What does it do? What do I click next?* within `5` seconds without scrolling.
- **Social Proof Proximity:** Place customer logos and a quantified metric (`"Trusted by 400+ RevOps teams — 3.2x faster close"`) directly adjacent to the primary CTA button.
- **Single Primary CTA:** Avoid competing equal-weight buttons (`Book Demo`, `Start Trial`, `Watch Video`, `Download PDF`) in the hero—pick one primary (`solid`) and at most one secondary (`ghost/link`).

## 3. WCAG 2.1 AA & Core Web Vitals Guardrails

- **Contrast & Keyboard:** Body text `>= 4.5:1` contrast, visible `:focus-visible` outlines, and full `Tab` navigation across modals and pricing toggles.
- **Performance Floor:** `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`—heavy unoptimized hero videos or blocking chat widgets directly tax paid-search CAC.
