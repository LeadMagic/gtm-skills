# Content Decay & Pruning Plan: [Company or Domain]

**Owner:** [Owner Name]
**Audit Date:** [YYYY-MM-DD]
**Data Window:** [Last 90 days vs. Prior Year 90 days — GSC + GA4]

## Decay & Cannibalization Summary

- **Total URLs Audited:** [N URLs]
- **Aggregate YoY Organic Click Delta:** [XX%]
- **Cannibalizing Query Clusters Identified:** [N clusters]
- **Action Breakdown:** [Refresh: N | Consolidate-301: N | Prune-410: N | Noindex: N]

## GSC & GA4 Content Audit Table

| URL | Primary Query | GSC Clicks (YoY Delta) | Impressions / Pos | Ref Domains / GA4 Conv | Action Code | Rationale |
|---|---|---|---|---|---|---|
| [/blog/url-1] | [query 1] | [120 (-40%)] | [4,200 / 8.4] | [12 RD / 9 conv] | Refresh | [High value, stale examples] |
| [/blog/url-2] | [query 2] | [35 (-62%)] | [1,900 / 14.2] | [3 RD / 1 conv] | Consolidate-301 | [Cannibalizes primary guide] |
| [/blog/url-3] | [query 3] | [0 (0%)] | [40 / 48.0] | [0 RD / 0 conv] | Prune-410 | [Deadwood, no links or intent] |
| [/events/url-4] | [query 4] | [4 (-50%)] | [180 / 26.0] | [0 RD / 0 conv] | Noindex | [Keep for sales, exclude from index] |

## 301 Redirect & Consolidation Map

| Source URL (Retired) | Destination URL (Survivor) | Status Code | Content Merged | Internal Links & Sitemap Cleanup |
|---|---|---|---|---|
| [/blog/url-2] | [/blog/url-1] | 301 | [Comparison table + FAQ] | [Update 6 internal links; drop from sitemap] |
| [/blog/url-5] | [/blog/url-1] | 301 | [Checklist section] | [Update 3 internal links; drop from sitemap] |

## Refresh Briefs & Thin-Content Remediation

- **Refresh Priority 1 ([URL]):** [Specific sections to add, data/screenshots to update, title/meta CTR rewrite]
- **Prune-410 & Noindex Execution:** [List URLs returning 410 vs. meta noindex, plus CMS/CDN rules]

## 30/60/90-Day Recovery Checkpoints

- **30-Day Checkpoint:** [Verify 301s/410s return expected HTTP codes, sitemap updated, GSC re-crawl complete]
- **60-Day Checkpoint:** [Confirm cannibalization resolved to 1 ranking URL per cluster and avg position improves]
- **90-Day Checkpoint:** [Measure YoY click recovery, CTR lift, and GA4 conversion/pipeline recovery]

## Quality Check

- [ ] Every audited URL has GSC metrics, backlink/conversion context, and an explicit action code
- [ ] All `Consolidate-301` URLs map to topically matching survivor URLs (no homepage redirects)
- [ ] Internal links and XML sitemaps are updated alongside redirects and `410` removals
- [ ] 30/60/90-day recovery checkpoints define measurable targets
