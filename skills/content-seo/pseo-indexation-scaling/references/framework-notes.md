# Programmatic SEO Indexation Scaling — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented technical SEO methodologies. Practitioner and company names are cited solely for educational reference.

## 1. Patrick Stox (Ahrefs) — Technical SEO & Crawl Budget Management

**Core Premise:** Search engines allocate finite crawl capacity based on crawl demand (popularity/links) and crawl health (server speed, error rates). Wasting crawl budget on duplicate or empty pSEO permutations starves revenue pages.

### Sitemap Sharding Rules
- Never exceed 50,000 URLs or 50 MB uncompressed per sitemap file; target **10,000–25,000 URLs per shard** so GSC Index Coverage reports isolate template-level drops immediately.
- Group sitemaps by **template + priority tier** (e.g., `sitemap-cities-tier1.xml`, `sitemap-integrations.xml`).
- Only update `<lastmod>` when page content or structured data meaningfully changes.

## 2. Jamie Indigo — Crawl Budget & Log-File Analysis

**Core Premise:** Google Search Console lags and samples; server access logs reveal exact Googlebot/Bingbot behavior in real time.

### Log-File & Kill-Switch Metrics
| Metric | Formula | Healthy Target | Kill-Switch Trigger |
|---|---|---|---|
| **Index Coverage Rate** | `Indexed URLs / Submitted Wave URLs` | >=80% at Day 28 | <65%–70% (pause next wave) |
| **Crawl-Waste Ratio** | `Bot hits on non-200 or non-indexable URLs / Total bot hits` | <15% | >30% (fix parameters/canonicals) |
| **Soft-404 / Thin Rate** | `Pages flagged Soft-404 or Crawled-not-indexed / Wave URLs` | <5% | >10% (enrich or prune template) |

## 3. Aleyda Solis — Large-Scale & Faceted SEO Architecture

**Core Premise:** Faceted and programmatic combinations must follow strict indexation rules before URLs are linked or submitted.

### Parameter & Facet Governance Matrix
| URL Pattern / Parameter | Search Demand? | Canonical / Robots Rule | Sitemap Inclusion |
|---|---|---|---|
| Single high-demand facet (`/tools/crm/salesforce`) | Yes | Self-referencing canonical, `index,follow` | Yes |
| Multi-facet combination (`?industry=fintech&size=smb`) | Low/None | `noindex,follow` or canonical to parent + `Disallow` if infinite | No |
| Sort / View params (`?sort=price`, `?view=grid`) | No | Canonical to base URL + `Disallow: /*?*sort=` | No |
| Pagination (`?page=2+`) | No | Self-canonical `noindex,follow` or `index,follow` with clean `<a>` links | No |
| Tracking params (`?utm_*`, `?ref=`) | No | Strip at edge/canonical to clean URL; block crawl if needed | No |

## 4. Worked Hypothetical Example (120,000-Page B2B Vendor Directory)

Suppose **DirectoryCo** (`example.com/vendors/`) plans 120,000 city + category + integration pages:
- **Wave 1 (1,000 URLs):** Top 50 categories x top 20 metros (`sitemap-vendors-w1.xml`), submitted + pinged via IndexNow for Bing.
- **Gate:** At Day 28, GSC shows 84% indexed (passes >=70% gate) and logs show 11% crawl-waste (passes <30% gate). Wave 2 (10,000 URLs) unlocks.
- **Kill-Switch Scenario:** If Wave 2 drops index coverage to 58% due to empty listings (<3 vendors per page), automatically apply `noindex,follow` to any page with <3 active records and halt Wave 3 until data density improves.
