# Schema Markup (JSON-LD) — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented structured data standards. Practitioner and vendor names are cited solely for educational reference.

## 1. Jarno van Driel — Schema.org Entity Graph & JSON-LD Patterns

**Core Premise:** JSON-LD works best as a connected knowledge graph (`@graph`) rather than isolated flat objects.

### `@id` Fragment Convention
| Entity | Canonical `@id` Pattern | Referenced By |
|---|---|---|
| `Organization` | `https://example.com/#organization` | `WebSite.publisher`, `Article.publisher`, `Person.worksFor`, `SoftwareApplication.publisher` |
| `WebSite` | `https://example.com/#website` | `WebPage.isPartOf` |
| `SoftwareApplication` | `https://example.com/#software` | `WebPage.mainEntity`, `Offer.itemOffered` |
| `Person` (Author) | `https://example.com/authors/jane-doe/#person` | `Article.author` |
| `WebPage` | `https://example.com/current-page/#webpage` | Top-level page container |

Using consistent `@id` URIs prevents search engines from creating duplicate, disconnected brand entities across templates.

## 2. Martha van Berkel (Schema App) — Connected Entity Graphs

**Core Premise:** Semantic clarity comes from linking internal commercial entities to external authoritative identifiers (`sameAs`) and nested relationships.

### B2B SaaS Entity Relationships
- **`Organization`** -> `sameAs`: Wikidata, LinkedIn company page, Crunchbase, GitHub, G2.
- **`SoftwareApplication`** -> `applicationCategory: "BusinessApplication"`, `operatingSystem: "Web"`, `offers` (`Offer` or `AggregateOffer` with `priceCurrency` and `price`).
- **`Article` / `TechArticle`** -> `author` (`Person` with `jobTitle` and `worksFor` pointing to `/#organization`), `about` / `mentions` linking to core product entities.

## 3. Google Search Central — Structured Data General Guidelines

**Core Premise:** Structured data must accurately represent visible page content and follow current rich-result eligibility policies.

### Current Deprecation & Restriction Guardrails
| Schema Type | Current Google Status | Guidance for B2B SaaS |
|---|---|---|
| `HowTo` | **Deprecated** (removed from rich results in Sept 2023) | Do not deploy expecting rich results |
| `FAQPage` | **Restricted** (rich results limited to authoritative gov & health sites since 2023) | Do not promise SERP FAQ accordions for SaaS; optional for semantic clarity only |
| `SoftwareApplication` | **Eligible** (when price/rating/category are visibly shown) | Strong fit for product & pricing pages |
| `Product` + `Offer` | **Eligible** | Use when tiers/pricing are visibly rendered |
| `Article` / `BreadcrumbList` / `VideoObject` / `Dataset` | **Eligible** | Standardize across blog, docs, webinar, and benchmark templates |

## 4. Worked Hypothetical Example

For `https://example.com/platform`:
- Emit one `<script type="application/ld+json">` block containing `@graph` with `WebPage`, `BreadcrumbList`, and `SoftwareApplication` referencing `https://example.com/#organization` via `@id`.
- Only include `"offers": {"@type": "Offer", "price": "99", "priceCurrency": "USD"}` if `$99/mo` is visibly printed on `/platform`.
- Validate first with Schema.org Validator (ensures graph edges resolve) and second with Google Rich Results Test (ensures no syntax or policy errors).
