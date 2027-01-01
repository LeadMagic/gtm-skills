# Paid Advertising — Cross-Platform Media Plan

## Context
- **Company / Product:** Acme Data — Enterprise Warehouse Sync
- **Owner:** Morgan Reyes (VP Marketing)
- **Date:** 2026-12-31
- **Total Monthly Budget:** $35,000
- **Target ACV / Gross Margin:** $25,000 / 80%

## Summary
Acme Data will allocate $35,000/month across LinkedIn Ads (42.9%), Google Ads (34.3%), and Meta B2B Ads (22.9%) to balance buying-committee demand creation with high-intent search capture and low-CPM retargeting. Base scenario modeling projects 14.57 won deals/month at a $2,401.78 blended CAC and 8.33x margin-adjusted ROAS.

## Channel Allocation & Playbook Routing
| Channel | Monthly Spend | Share (%) | Primary Funnel Role | Execution Playbook | Primary KPI |
|---|---|---|---|---|---|
| LinkedIn Ads | $15,000 | 42.9% | Buying-committee demand & ABM (TLA/Doc/Image) | `linkedin-ads-playbook` | Cost per SQL |
| Google Ads | $12,000 | 34.3% | High-intent Search & Brand-Excluded PMax | `google-ads-playbook` | Cost per SQL |
| Meta B2B Ads | $8,000 | 22.9% | Retargeting & 1% Lookalike prospecting | `meta-b2b-ads-playbook` | Margin-Adj ROAS |

## Blended CAC & Margin-Adjusted ROAS Scenarios
| Scenario | Total Spend | Leads | SQLs | Won Deals | Won ARR | Gross Profit | Blended CAC | Gross ROAS | Margin-Adj ROAS |
|---|---|---|---|---|---|---|---|---|---|
| Conservative (-20%) | $28,000.00 | 178.0 | 55.9 | 11.66 | $291,450.00 | $233,160.00 | $2,401.78 | 10.41x | 8.33x |
| Base (100%) | $35,000.00 | 222.5 | 69.9 | 14.57 | $364,312.50 | $291,450.00 | $2,401.78 | 10.41x | 8.33x |
| Scale (+30%) | $45,500.00 | 289.3 | 90.8 | 18.94 | $473,606.25 | $378,885.00 | $2,401.78 | 10.41x | 8.33x |

- **Break-Even Gross ROAS:** `1.25x` (`1 / 0.80 Gross Margin`)

## Cross-Platform Tracking & Attribution Governance
- **UTM Standard:** Enforced lowercase `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` validated via `tracking-plan` `utm-validator.py`.
- **Server-Side Conversion Sync:** Google `gclid` OCI, LinkedIn CAPI + `li_fat_id`, and Meta CAPI with `event_id` deduplication.
- **Self-Reported & CRM Attribution:** Required "How did you hear about us?" field on demo forms mapped to Salesforce Opportunity Source.

## Quality Check
- [x] Budget allocation meets channel minimums and routes to dedicated playbooks
- [x] Blended CAC ($2,401.78), Gross ROAS (10.41x), and Margin-Adjusted ROAS (8.33x) reconcile across all 3 scenarios
- [x] Server-side conversion syncs (`gclid`, `li_fat_id`, Meta `event_id`) documented
- [x] Legacy LinkedIn Text Ads excluded from format mix

## Next Steps
1. Finalize LinkedIn Thought Leader and Document Ads creative batch via `linkedin-ads-playbook`.
2. Attach `Acme_Brand_Terms_Exclusion` list to Google PMax via `google-ads-playbook`.
3. Verify Meta Pixel + CAPI `event_id` deduplication via `meta-b2b-ads-playbook`.
