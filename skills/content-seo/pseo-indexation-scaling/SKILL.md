---
name: pseo-indexation-scaling
description: >-
  Use when scaling programmatic SEO from 1,000 to 1,000,000+ pages. Produces
  an XML sitemap partitioning spec, hub-and-spoke internal-link architecture,
  canonical/parameter governance table, IndexNow/rollout cadence, and numeric
  index-coverage kill-switch thresholds.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: content-seo
  tags: [pseo, programmatic-seo, crawl-budget, sitemaps, indexation, technical-seo]
  related_skills: [pseo-strategy, technical-seo-audit, content-decay-pruning, schema-markup]
  frameworks:
    - "Patrick Stox (Ahrefs) — Technical SEO & Crawl Budget Management"
    - "Jamie Indigo — Crawl Budget & Log-File Analysis"
    - "Aleyda Solis — Large-Scale & Faceted SEO Architecture"
---

# Programmatic SEO Indexation Scaling

## Overview

Programmatic SEO (pSEO) projects rarely fail because of template copy alone—they fail when 50,000+ URLs ship in a single deploy without sitemap sharding, parameter governance, or crawl-waste controls. Search engines hit soft-404 and "Crawled - currently not indexed" walls, dragging down crawl budget for high-converting commercial pages.

This skill defines the operational scaling layer for 1,000 to 1,000,000+ programmatic pages: sharded XML sitemaps, bounded hub-and-spoke internal linking, canonical/parameter rules, phased rollout waves, and hard numeric kill-switches when index coverage drops below threshold.

## When to Use

- User asks to "scale programmatic SEO", "shard XML sitemaps", or "manage crawl budget for 50k+ pages"
- User is seeing "Crawled - currently not indexed" or "Discovered - currently not indexed" across pSEO templates
- User needs canonical and URL parameter rules for faceted or directory-style pages
- User wants phased rollout waves and IndexNow/submission cadence before shipping a large pSEO build

Do NOT use for:
- Choosing pSEO keywords, data sources, or page templates — use `pseo-strategy`
- Auditing small-site editorial decay and 301 redirects — use `content-decay-pruning`
- General sitewide Core Web Vitals or single-template audits — use `technical-seo-audit`

## Authoritative Foundations

- **Patrick Stox (Ahrefs) — Technical SEO & Crawl Budget Management.** Quantifies how crawl demand and host load limit large-site discovery, and why faceted parameter combinations and soft-404s waste finite Googlebot capacity.
- **Jamie Indigo — Crawl Budget & Log-File Analysis.** Uses server log status codes, crawl frequency by directory, and bot hit-to-index ratios to detect crawl traps before rankings collapse.
- **Aleyda Solis — Large-Scale & Faceted SEO Architecture.** Establishes deterministic indexation rules for multi-attribute URLs (which facets get self-canonicalized vs. canonicalized to parent vs. `noindex` / `robots.txt` blocked).

## Step-by-Step Process

### Phase 1: Partition XML Sitemaps by Template & Freshness

1. Cap each child XML sitemap at <=50,000 URLs (prefer 10,000–25,000 per shard for fast GSC diagnostics).
2. Shard sitemaps by **page template** and **priority tier** (e.g., `sitemap-integrations-t1.xml`, `sitemap-directories-us.xml`), never mixing high-converting hubs with low-demand long-tail permutations.
3. Populate `<lastmod>` only when meaningful content/data changes; omit `<changefreq>` and `<priority>`.

### Phase 2: Design Hub-and-Spoke Internal-Link Architecture

1. Ensure every programmatic leaf page is reachable within <=3–4 clicks from a crawlable HTML hub or paginated index.
2. Cap outgoing internal links per page (typically <=100–150 contextual links) and build lateral cross-links only between topically adjacent spokes (e.g., same category or region) to prevent flat link dilution.

### Phase 3: Enforce Canonical & Parameter Governance

1. Define an explicit rule for every URL parameter (`sort`, `page`, `utm_*`, multi-select filters): indexable self-canonical vs. canonical to parent vs. `noindex,follow` vs. `robots.txt` disallow.
2. Enforce strict URL normalization (lowercase, trailing slash policy, sorted parameter order) so duplicate permutations never enter crawl queues.

### Phase 4: Execute Phased Rollout Waves & Kill-Switch Thresholds

1. Ship in waves (Wave 1: top 500–1,000 highest-demand pages; Wave 2: next 5,000; Wave 3: long tail) and use IndexNow for Bing/Yandex where supported.
2. Define numeric **kill-switch thresholds** (e.g., pause Wave 2+ if Wave 1 28-day index coverage <70%, crawl-waste ratio >30%, or soft-404 rate >5%).

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Sitemap Partitioning Specification
2. Hub-and-Spoke Internal-Link Architecture
3. Canonical & Parameter Governance Table
4. Rollout Waves & IndexNow Cadence
5. Thin-Page Kill-Switch Thresholds
6. Quality Check

## Quality Check

- [ ] Sitemap shards stay well under 50,000 URLs and separate templates/tiers cleanly
- [ ] Hub-and-spoke click depth (<=4 clicks) and per-page link caps are explicitly specified
- [ ] Canonical/parameter table covers pagination, sorting, tracking params, and multi-select facets
- [ ] Rollout plan sequences waves with IndexNow/GSC inspection cadence
- [ ] Kill-switch thresholds use concrete numeric percentages for index coverage and crawl waste

## Common Pitfalls

1. **Shipping 100,000+ pages on Day 1.** Floods crawl queue with unproven thin pages and triggers sitewide quality suppression. *Fix:* Gate Wave 2+ behind Wave 1 indexation >=70%.
2. **Leaving multi-filter combinations crawlable.** Generates millions of near-empty URLs. *Fix:* Allow only single-facet high-demand combinations; `noindex` or `Disallow` 2+ facet permutations.
3. **Putting all URLs in one giant sitemap.** Hides which template is failing to index in GSC. *Fix:* Shard by template and rollout wave.

## Execution Artifacts

- `references/framework-notes.md` — Scaling rules from Patrick Stox, Jamie Indigo, and Aleyda Solis
- `templates/output-template.md` — Operational pSEO indexation and kill-switch specification template
- `scripts/check-output.py` — Validator enforcing sitemap shards, parameter governance table, rollout waves, and numeric kill-switch thresholds

## Related Skills

- **pseo-strategy**: Designing pSEO keyword matrices, datasets, and page templates
- **technical-seo-audit**: Sitewide log-file, rendering, and status-code diagnostics
- **content-decay-pruning**: Consolidating or pruning underperforming pages post-launch
- **schema-markup**: Templated JSON-LD `@graph` markup for programmatic pages
