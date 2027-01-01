---
name: schema-markup
description: >-
  Use when designing B2B SaaS JSON-LD structured data, entity @id graphs, or
  page-type schema eligibility matrices. Produces valid copy-paste JSON-LD
  blocks, Google rich-result deprecation guardrails, and Schema.org validation
  checklists.
license: MIT
compatibility: Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, Goose, Hermes, Windsurf, Zed
metadata:
  version: "1.0.0"
  author: jesse
  category: content-seo
  tags: [schema-markup, json-ld, structured-data, entity-graph, technical-seo]
  related_skills: [technical-seo-audit, ai-visibility-audit, faq-seo, aeo-strategy]
  frameworks:
    - "Jarno van Driel — Schema.org Entity Graph & JSON-LD Patterns"
    - "Martha van Berkel (Schema App) — Connected Entity Graphs"
    - "Google Search Central — Structured Data General Guidelines"
---

# Schema Markup (JSON-LD)

## Overview

Most B2B SaaS sites either ship isolated, disconnected JSON-LD snippets per template or chase deprecated rich-result types that Google no longer renders. Disconnected snippets fail to clarify which `Organization` publishes the `SoftwareApplication`, who authored the `Article`, and how pricing `Offer` nodes relate to the product.

This skill builds a connected B2B SaaS JSON-LD entity graph using stable `@id` URIs, maps page templates to eligible Schema.org types, enforces Google deprecation guardrails (`HowTo` deprecated in 2023; `FAQPage` rich results restricted to government and health sites), and outputs valid copy-paste JSON-LD blocks.

## When to Use

- User asks to "write JSON-LD schema", "build an entity graph", or "audit structured data"
- User is launching product, pricing, blog, video, or dataset pages and needs Schema.org coverage
- User wants to connect `Organization`, `SoftwareApplication`, `Article`, and `BreadcrumbList` via `@id`
- User asks whether `FAQPage` or `HowTo` schema still triggers Google rich results

Do NOT use for:
- Auditing crawlability, redirects, or Core Web Vitals — use `technical-seo-audit`
- Optimizing FAQ copy and People Also Ask targeting — use `faq-seo`
- Measuring LLM citation share across answer engines — use `ai-visibility-audit`

## Authoritative Foundations

- **Jarno van Driel — Schema.org Entity Graph & JSON-LD Patterns.** Establishes `@graph` arrays and deterministic `@id` fragment URIs (e.g., `https://example.com/#organization`) so multiple entities on a page reference one canonical node without duplication.
- **Martha van Berkel (Schema App) — Connected Entity Graphs.** Connects internal entities (`Organization` -> `SoftwareApplication` -> `Offer`, `Article` -> `Person` -> `Organization`) and external knowledge graphs via `sameAs` links (Wikidata, LinkedIn, Crunchbase, G2).
- **Google Search Central — Structured Data General Guidelines.** Defines strict eligibility, visible-content parity (never mark up hidden text), and deprecation boundaries (Google deprecated `HowTo` rich results in September 2023 and restricted `FAQPage` rich results to authoritative government and health websites).

## Step-by-Step Process

### Phase 1: Map Page Types to Eligible Schema Types

Audit every B2B SaaS template against actual rich-result and entity-graph eligibility:
- **Homepage / About:** `Organization` (with `sameAs`, `logo`, `contactPoint`) + `WebSite`
- **Product / Platform Pages:** `SoftwareApplication` (or `Product` + `Offer` / `AggregateOffer` when pricing is visible on-page)
- **Blog / Research / Docs:** `Article` / `TechArticle` + `Person` (`author`) + `BreadcrumbList`
- **Webinars / Product Tours:** `VideoObject` (when a real video embed + transcript/thumbnail exist)
- **Benchmarks / Public Data:** `Dataset` (only for downloadable/structured data tables)

### Phase 2: Design the `@id` Entity Graph

1. Assign one canonical `@id` per global entity (e.g., `/#organization`, `/#software`, `/#website`).
2. Reference those `@id` URIs from `publisher`, `author.worksFor`, `isPartOf`, and `offers` instead of repeating full objects on every page.
3. Add `sameAs` links only to authoritative public profiles (LinkedIn, GitHub, Crunchbase, Wikidata).

### Phase 3: Write Valid JSON-LD Blocks & Apply Deprecation Guardrails

1. Generate copy-paste JSON-LD blocks using `@context: "https://schema.org"` and `@graph` where multiple entities coexist.
2. Enforce visible-content parity: only include `AggregateRating`, `Offer` price, or `VideoObject` duration if visibly rendered on the page.
3. Exclude `HowTo` rich-result claims (deprecated by Google in 2023) and note that `FAQPage` markup no longer earns rich results for commercial SaaS sites (restricted to gov/health), even if kept strictly for semantic clarity.

### Phase 4: Validate & Monitor

Run every template through the Schema.org Validator (syntax + graph edges) and Google Rich Results Test (rich-result eligibility), then monitor Search Console Enhancements reports after deployment.

## Output Format

Deliver a structured markdown report matching `templates/output-template.md`:
1. Page-Type to Schema Eligibility Matrix
2. Entity `@id` Linking Architecture
3. JSON-LD Implementation Blocks (>=2 valid JSON-LD code blocks)
4. Deprecation & Eligibility Guardrails
5. Rich Results & Schema.org Validation Checklist
6. Quality Check

## Quality Check

- [ ] Page-type matrix covers at least 4 B2B SaaS templates with clear eligibility rationale
- [ ] Every JSON-LD block parses as valid JSON and includes `@context`, `@type`, and `@id`
- [ ] Entity `@id` references connect `Organization`, `SoftwareApplication`/`Product`, and `Article`/`BreadcrumbList`
- [ ] Deprecation guardrails explicitly call out `HowTo` (2023) and `FAQPage` (gov/health restriction)
- [ ] Visible-content parity is verified for all pricing, rating, and video properties

## Common Pitfalls

1. **Promising rich results from `FAQPage` or `HowTo` on SaaS pages.** *Fix:* State Google's 2023 deprecation/restriction explicitly and focus rich-result effort on `SoftwareApplication`, `Product`/`Offer`, `VideoObject`, `Article`, and `BreadcrumbList`.
2. **Duplicate `Organization` nodes on every page.** *Fix:* Use one stable `/#organization` `@id` and reference `{"@id": "https://example.com/#organization"}`.
3. **Marking up invisible ratings or fake prices.** Google issues manual actions for hidden structured data. *Fix:* Require 1:1 parity with visible DOM copy.

## Execution Artifacts

- `references/framework-notes.md` — Entity graph rules from Jarno van Driel, Schema App, and Google Search Central
- `templates/output-template.md` — Structured schema blueprint and JSON-LD delivery template
- `scripts/check-output.py` — Validator enforcing eligibility matrix, >=2 valid parsed JSON-LD blocks with `@context`/`@type`/`@id`, and deprecation guardrails
- `scripts/fixtures/fail-hollow-skeleton.md` — Supporting execution artifact
- `scripts/fixtures/fail-invalid-jsonld.md` — Supporting execution artifact
- `scripts/fixtures/fail-missing-deprecation-guardrails.md` — Supporting execution artifact
- `scripts/fixtures/fail-thin-matrix-single-block.md` — Supporting execution artifact
- `scripts/fixtures/pass-example.md` — Supporting execution artifact
- `scripts/jsonld-validator.py` — Supporting execution artifact
- `assets/schema-org-rules.json` — Supporting execution artifact

## Related Skills

- **technical-seo-audit**: Crawlability, rendering, and sitewide technical SEO checks
- **ai-visibility-audit**: Auditing how AI answer engines parse and cite your entities
- **faq-seo**: Writing high-intent FAQ sections for users and answer engines
- **aeo-strategy**: Broader answer-engine optimization content architecture
