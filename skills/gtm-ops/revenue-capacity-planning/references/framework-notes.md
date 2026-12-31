# Revenue Capacity Planning — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented Revenue Operations and SaaS capacity methodologies. Authors, books, and organizations are cited for educational reference only and do not imply endorsement.

## 1. Dave Kellogg & Mark Roberge — Attainment-Adjusted Ramp Capacity

**Core Premise:** Naive top-down capacity (`Headcount x Quota`) fails because ramp, attainment, and attrition compound downward:

$$\text{Effective Capacity} = \sum_{m=1}^{12} (\text{Active FTE}_m \times \text{Ramp\%}_m \times \text{Monthly Quota}) \times \text{P50 Attainment} \times (1 - \text{Attrition Haircut})$$

### Standard B2B SaaS Ramp & Quota Guardrails
| Segment | Typical Ramp (Months) | Street Quota : OTE | Target P50 Attainment | Required Pipeline Coverage |
|---|---|---|---|---|
| **SMB** | 2–3 months | 4.0x – 5.0x | 80% – 85% | 2.5x – 3.0x |
| **Mid-Market** | 4–5 months | 4.5x – 5.5x | 75% – 80% | 3.0x – 3.5x |
| **Enterprise** | 6–9 months | 5.0x – 6.0x | 70% – 75% | 3.5x – 4.5x |

## 2. Jeff Ignacio — PEAS & FAST RevOps Frameworks

### PEAS Readiness Pillars (Gate Before Scaling Headcount)
- **Process:** Documented stage definitions, MEDDPICC/SPICED exit criteria, handoff SLAs, and forecast cadence.
- **Enablement:** Role-based onboarding curriculum, call coaching rubrics, and ramp certification gates.
- **Advisory:** Capacity/scenario modeling, board reporting, and win/loss unit-economic diagnostics.
- **Systems:** Clean CRM/MAP/warehouse data model, automated routing, and territory assignment rules.

### FAST Governance Principles
**Focus** (fewer high-impact RevOps bets), **Alignment** (shared definitions across Marketing/Sales/CS), **Simplicity** (minimum viable fields and stages), **Teamwork** (joint GTM operating cadence).

## 3. Stephen G. Diorio & Chris Hummel (*Revenue Operations*) & Rosalyn Santa Elena

Treat Marketing, SDR, AE, and CS capacity as one connected supply chain: territory potential and demand-gen investment must scale *ahead* of AE seat additions so quota capacity converts into bookings.
