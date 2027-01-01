# Programmatic SEO Indexation Scaling Plan: [Company or Project]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Target Scale:** [Total planned URLs across N templates]

## Sitemap Partitioning Specification

| Sitemap File | Template / Tier | URL Count Cap | Update Cadence | `<lastmod>` Rule |
|---|---|---|---|---|
| [sitemap-hubs.xml] | [Category & Region Hubs] | [5,000] | [Daily] | [On hub item change] |
| [sitemap-spokes-w1.xml] | [Tier-1 Programmatic Spokes] | [20,000] | [Weekly] | [On data refresh >=10%] |
| [sitemap-spokes-w2.xml] | [Tier-2 Long-Tail Spokes] | [25,000] | [Bi-weekly] | [On data refresh >=10%] |

## Hub-and-Spoke Internal-Link Architecture

- **Maximum Click Depth:** [<= 3 clicks from homepage/directory root to any leaf page]
- **Hub Pagination & Directory Structure:** [HTML paginated hubs linking 25-50 spokes per page]
- **Per-Page Internal Link Cap:** [<= 120 links per page; lateral links restricted to top 6-8 adjacent spokes]
- **Orphan Page Prevention:** [Automated weekly crawl check ensuring 0% orphan rate]

## Canonical & Parameter Governance Table

| URL / Parameter Pattern | Indexable? | Canonical Target | Robots / Meta Directive | Sitemap Included? |
|---|---|---|---|---|
| `/[directory]/[category]/[slug]` | Yes | Self-canonical | `index,follow` | Yes (when >= minimum data threshold) |
| `?sort=*` / `?view=*` | No | Clean base URL | `Disallow` in `robots.txt` | No |
| `?page=2+` | Conditional | Self-canonical | `noindex,follow` (or clean pagination) | No |
| Multi-facet (`?a=*&b=*`) | No | Parent category URL | `noindex,follow` | No |
| `?utm_*` / `?gclid=*` | No | Clean base URL | Edge parameter stripping | No |

## Rollout Waves & IndexNow Cadence

- **Wave 1 (Pilot):** [N URLs — highest-demand, highest-data-density pages; submit sitemap + IndexNow ping]
- **Wave 2 (Expansion):** [N URLs — unlocked only after Wave 1 passes Day-28 kill-switch gates]
- **Wave 3 (Long Tail):** [N URLs — gated by log-file crawl-waste ratio and soft-404 thresholds]

## Thin-Page Kill-Switch Thresholds

- **Minimum Data Density Gate:** [Do not index pages with fewer than N records/entities]
- **Index Coverage Kill-Switch:** [Pause next wave if 28-day GSC index coverage < 70%]
- **Crawl-Waste Ratio Trigger:** [Halt rollout if server logs show > 25% bot hits on non-200 or noindex URLs]
- **Soft-404 / "Crawled - Not Indexed" Cap:** [Auto-noindex template cohort if > 10% fall into Crawled-not-indexed]

## Quality Check

- [ ] Sitemaps sharded by template/wave well below 50,000 URLs each
- [ ] Hub-and-spoke click depth and per-page link caps documented
- [ ] Canonical and parameter rules cover pagination, sorting, multi-facets, and tracking params
- [ ] Numeric kill-switch percentages defined for index coverage, crawl waste, and thin pages
