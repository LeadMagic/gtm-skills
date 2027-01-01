# Campaign Analytics — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Winning by Design's Bowtie Model, David Skok's SaaS Metrics, and Avinash Kaushik's Digital Marketing Measurement Model (DMMM).

## 1. Avinash Kaushik DMMM — Objective-to-KPI Hierarchy

Every campaign report must connect **Business Objective -> Goal -> KPI -> Target -> Segment** before presenting channel numbers:

| Funnel Stage (Bowtie) | Primary KPI | Healthy B2B Benchmark | Action Trigger (Red Flag) |
|---|---|---|---|
| **Awareness -> Visitor** | Qualified ICP traffic / impressions | `>= 60%` target-geo/ICP match | `< 40%` ICP match -> tighten targeting |
| **Visitor -> Lead / MQL** | Landing page conversion rate | `2.5% – 6.0%` (demo/offer dependent) | `< 1.5%` -> audit offer-message match |
| **Lead -> SQO / Meeting** | MQL-to-SQO acceptance rate | `15% – 30%` inbound; `1% – 3%` cold outbound | `< 10%` inbound -> tighten qualification / speed-to-lead |
| **SQO -> Closed-Won** | Opportunity win rate | `18% – 28%` B2B SaaS | `< 15%` -> inspect sales qualification & pricing fit |

## 2. Winning by Design Bowtie — Volume vs. Conversion vs. Time

Campaign bottlenecks occur in either **Conversion Rate (\(CR_n\))** or **Time-to-Convert (\(\Delta t_n\))**. Never increase ad spend or send volume into a broken conversion step:
- **Cold Outbound Gate:** Pause and rewrite if bounce `> 2%`, spam complaints `> 0.1%`, or positive reply rate `< 0.5%` after `500` delivered contacts.
- **Paid Acquisition Gate:** Pause creative/ad-set if Cost per SQO exceeds `0.33x` target CAC or if SQL-to-Opp rate trails organic baseline by `> 40%`.

## 3. David Skok Unit-Economics Guardrail

Evaluate every campaign on **fully loaded Cost per SQO** and **implied CAC**, not Cost per Click or Cost per Lead:

\[
\text{Implied Campaign CAC} = \frac{\text{Ad/Tool Spend + Creative/Agency Fees}}{\text{Closed-Won Customers}}
\]

If implied campaign CAC payback exceeds `12` months (SMB) or `18` months (Enterprise), reallocate budget to higher-converting segments before scaling.
