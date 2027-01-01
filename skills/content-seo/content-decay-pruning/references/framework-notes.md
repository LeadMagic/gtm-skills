# Content Decay & Pruning — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented SEO methodologies. Practitioner and company names are cited solely for educational reference.

## 1. Kevin Indig (Growth Memo) — Content Decay & Pruning Frameworks

**Core Premise:** Content decay occurs when freshness drops, SERP intent shifts, or competitors publish deeper resources. Pruning without triage destroys equity; refreshing everything wastes editorial capacity.

### Decay Triage Thresholds
| Signal | Threshold | Interpretation |
|---|---|---|
| **Click Decay** | >=25% YoY drop (last 90d vs. prior year) | Active ranking or CTR loss; inspect SERP changes |
| **Position Slip** | Avg position drops >=3 spots while impressions hold | Relevance or freshness gap vs. newer competitors |
| **Zombie Page** | <10 clicks/quarter, 0 referring domains, 0 conversions | Candidate for `Consolidate-301` or `Prune-410` |

## 2. Aleyda Solis — SEO Content Consolidation & Pruning

**Core Premise:** Separate technical index hygiene from topical consolidation so link equity flows into one canonical winner per search intent.

### Disposition Decision Matrix
| Action Code | When to Use | Technical Execution |
|---|---|---|
| `Refresh` | Page matches current intent, has backlinks or conversions, and needs updated depth/data | Keep URL, update content, refresh `dateModified`, rebuild internal links |
| `Consolidate-301` | 2+ URLs target the same intent and split authority | Merge best sections into winner URL, `301` retired URLs, update internal anchors |
| `Prune-410` | Zero traffic, zero backlinks, zero business value, no topical equivalent | Remove URL, return HTTP `410 Gone`, drop from XML sitemap |
| `Noindex` | Useful for humans/sales (e.g., old webinars, thin archives) but bad for search | Add `<meta name="robots" content="noindex,follow">`, exclude from sitemap |

## 3. Eli Schwartz — Product-Led SEO

**Core Premise:** Never judge a page purely by raw traffic volume. A bottom-of-funnel comparison or integration page with 80 monthly visits and 6 demo requests outweighs a top-of-funnel glossary post with 4,000 visits and zero pipeline.

- Always join **GSC clicks** with **GA4 conversions / CRM pipeline** before pruning.
- Protect product-led pages with `Refresh` even when absolute traffic is modest.

## 4. Google Search Central — Creating Helpful, People-First Content

**Core Premise:** Sitewide quality evaluation considers the aggregate helpfulness of indexed URLs. Leaving large volumes of thin, redundant, or outdated pages indexed can depress overall domain visibility.

- Remove or `noindex` expired announcements, thin tag pages, and near-duplicate variations.
- Ensure refreshed pages add original data, updated screenshots, or clearer buyer workflows rather than merely changing the publish year.

## 5. Worked Hypothetical Example

Suppose `example.com/blog` has 180 posts and organic clicks fell 28% YoY:
- `/blog/b2b-lead-scoring-2023` (clicks -42%, 14 referring domains) -> **`Refresh`**: update scoring models, add CRM screenshots, keep URL.
- `/blog/lead-scoring-guide` + `/blog/what-is-lead-scoring` (splitting impressions 52%/48% on `"lead scoring"`) -> **`Consolidate-301`**: merge into `/blog/b2b-lead-scoring-2023`, `301` the secondary post.
- `/blog/company-holiday-party-2021` (0 clicks, 0 links, 0 conversions) -> **`Prune-410`**: return `410`, remove from sitemap.
- `/events/q1-webinar-recap` (used by sales follow-ups, 3 organic clicks) -> **`Noindex`**: keep live for links, add `noindex,follow`.
