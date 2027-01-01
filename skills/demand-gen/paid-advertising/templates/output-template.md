# Paid Advertising — Cross-Platform Media Plan

## Context
- **Company / Product:** [Company Name — Product]
- **Owner:** [Owner Name]
- **Date:** [YYYY-MM-DD]
- **Total Monthly Budget:** [$Total Budget]
- **Target ACV / Gross Margin:** [$ACV] / [Gross Margin%]

## Summary
[One paragraph summarizing the cross-platform channel mix, primary pipeline goals, margin-adjusted ROAS target, and attribution governance.]

## Channel Allocation & Playbook Routing
| Channel | Monthly Spend | Share (%) | Primary Funnel Role | Execution Playbook | Primary KPI |
|---|---|---|---|---|---|
| LinkedIn Ads | [$LI_Spend] | [LI_%] | Buying-committee demand & ABM (TLA/Doc/Image) | `linkedin-ads-playbook` | Cost per SQL |
| Google Ads | [$GG_Spend] | [GG_%] | High-intent Search & Brand-Excluded PMax | `google-ads-playbook` | Cost per SQL |
| Meta B2B Ads | [$MT_Spend] | [MT_%] | Retargeting & Lookalike prospecting | `meta-b2b-ads-playbook` | Margin-Adj ROAS |

## Blended CAC & Margin-Adjusted ROAS Scenarios
| Scenario | Total Spend | Leads | SQLs | Won Deals | Won ARR | Gross Profit | Blended CAC | Gross ROAS | Margin-Adj ROAS |
|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | [$Spend_-20] | [Leads_-20] | [SQLs_-20] | [Deals_-20] | [$ARR_-20] | [$GP_-20] | [$CAC_-20] | [GROAS_-20x] | [MROAS_-20x] |
| Base (100%) | [$Spend_Base] | [Leads_Base] | [SQLs_Base] | [Deals_Base] | [$ARR_Base] | [$GP_Base] | [$CAC_Base] | [GROAS_Basex] | [MROAS_Basex] |
| Scale (+30%) | [$Spend_+30] | [Leads_+30] | [SQLs_+30] | [Deals_+30] | [$ARR_+30] | [$GP_+30] | [$CAC_+30] | [GROAS_+30x] | [MROAS_+30x] |

- **Break-Even Gross ROAS:** `[BreakEven_ROASx]` (`1 / Gross Margin`)

## Cross-Platform Tracking & Attribution Governance
- **UTM Standard:** [Enforced lowercase utm_source, utm_medium, utm_campaign, utm_content via tracking-plan]
- **Server-Side Conversion Sync:** [Google gclid OCI, LinkedIn CAPI + li_fat_id, Meta CAPI with event_id deduplication]
- **Self-Reported & CRM Attribution:** [How did you hear about us? + CRM Opportunity source]

## Quality Check
- [ ] Budget allocation meets channel minimums and routes to dedicated playbooks
- [ ] Blended CAC, Gross ROAS, and Margin-Adjusted ROAS reconcile across all 3 scenarios
- [ ] Server-side conversion syncs (`gclid`, `li_fat_id`, Meta `event_id`) documented
- [ ] Legacy LinkedIn Text Ads excluded from format mix

## Next Steps
1. [Action 1]
2. [Action 2]
3. [Action 3]
