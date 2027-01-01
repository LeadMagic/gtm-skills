# Schema Markup Blueprint: [Company or Domain]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Primary Domain:** [https://example.com]

## Page-Type to Schema Eligibility Matrix

| Page Template | URL Pattern | Primary Schema Type(s) | Supporting Nodes | Rich Result Eligible? | Visible-Content Parity Check |
|---|---|---|---|---|---|
| Homepage | `/` | `Organization`, `WebSite` | `ContactPoint`, `sameAs` | Logo / Sitelinks | [Verify brand name, logo, social links] |
| Product / Pricing | `/platform`, `/pricing` | `SoftwareApplication`, `Product`, `Offer` | `BreadcrumbList` | Yes (with visible price/rating) | [Verify tier prices match DOM] |
| Blog / Guide | `/blog/*` | `Article`, `BreadcrumbList` | `Person` | Yes (`Article` + Breadcrumb) | [Verify author bio & dates match DOM] |
| Video / Webinar | `/resources/*` | `VideoObject`, `BreadcrumbList` | `Organization` | Yes (when video is primary) | [Verify embed, duration, thumbnail] |

## Entity @id Linking Architecture

- **Organization `@id`:** `[https://example.com/#organization]`
- **WebSite `@id`:** `[https://example.com/#website]`
- **Core Product `@id`:** `[https://example.com/#software]`
- **Author `@id` Pattern:** `[https://example.com/team/<slug>/#person]`
- **External `sameAs` Links:** [LinkedIn, Crunchbase, GitHub, Wikidata URLs]

## JSON-LD Implementation Blocks

### Block 1: Homepage (`Organization` + `WebSite`)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "[Brand Name]",
      "url": "https://example.com/",
      "sameAs": [
        "https://www.linkedin.com/company/example"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com/",
      "name": "[Brand Name]",
      "publisher": {
        "@id": "https://example.com/#organization"
      }
    }
  ]
}
```

### Block 2: Product Page (`SoftwareApplication` + `BreadcrumbList`)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "SoftwareApplication",
      "@id": "https://example.com/#software",
      "name": "[Product Name]",
      "applicationCategory": "BusinessApplication",
      "operatingSystem": "Web",
      "publisher": {
        "@id": "https://example.com/#organization"
      },
      "offers": {
        "@type": "Offer",
        "price": "[99]",
        "priceCurrency": "USD"
      }
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://example.com/platform/#breadcrumb",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "https://example.com/"
        }
      ]
    }
  ]
}
```

## Deprecation & Eligibility Guardrails

- **HowTo Schema:** [Explicitly excluded — Google deprecated HowTo rich results in September 2023]
- **FAQPage Schema:** [No SERP rich-result claims — restricted to authoritative government and health sites]
- **Hidden Markup Rule:** [Confirm all Offer prices, ratings, and FAQ/Article fields are visibly rendered on-page]

## Rich Results & Schema.org Validation Checklist

- [ ] Validate `@graph` syntax and `@id` resolution in Schema.org Validator
- [ ] Validate rich-result eligibility in Google Rich Results Test for every template
- [ ] Confirm zero console/CMS duplicate JSON-LD injections from overlapping SEO plugins
- [ ] Monitor Google Search Console Enhancements weekly post-deploy

## Quality Check

- [ ] Matrix covers >=4 page templates with visible-content parity notes
- [ ] All JSON-LD blocks parse cleanly and include `@context`, `@type`, and `@id`
- [ ] Deprecation guardrails explicitly document `HowTo` and `FAQPage` limits
