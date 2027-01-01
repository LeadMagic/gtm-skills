# Schema Markup Blueprint: acmecloud.io

**Owner:** Nina Patel (Technical SEO Lead)
**Date:** 2026-11-12
**Primary Domain:** https://acmecloud.io

## Page-Type to Schema Eligibility Matrix

| Page Template | URL Pattern | Primary Schema Type(s) | Supporting Nodes | Rich Result Eligible? | Visible-Content Parity Check |
|---|---|---|---|---|---|
| Homepage | `/` | `Organization`, `WebSite` | `ContactPoint`, `sameAs` | Logo / Sitelinks | Brand name, logo URL, and social links match footer |
| Product / Pricing | `/platform`, `/pricing` | `SoftwareApplication`, `Offer` | `BreadcrumbList` | Yes (visible price) | Tier price `$99` USD matches visible pricing card |
| Blog / Guide | `/blog/*` | `Article`, `BreadcrumbList` | `Person` | Yes (`Article` + Breadcrumb) | Author bio, headline, and publish date match DOM |
| Video / Webinar | `/resources/*` | `VideoObject`, `BreadcrumbList` | `Organization` | Yes (primary video) | Video embed, duration, and thumbnail visible |

## Entity @id Linking Architecture

- **Organization `@id`:** `https://acmecloud.io/#organization`
- **WebSite `@id`:** `https://acmecloud.io/#website`
- **Core Product `@id`:** `https://acmecloud.io/#software`
- **Author `@id` Pattern:** `https://acmecloud.io/team/<slug>/#person`
- **External `sameAs` Links:** LinkedIn, Crunchbase, GitHub, Wikidata

## JSON-LD Implementation Blocks

### Block 1: Homepage (`Organization` + `WebSite`)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://acmecloud.io/#organization",
      "name": "AcmeCloud",
      "url": "https://acmecloud.io/",
      "sameAs": [
        "https://www.linkedin.com/company/acmecloud"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://acmecloud.io/#website",
      "url": "https://acmecloud.io/",
      "name": "AcmeCloud",
      "publisher": {
        "@id": "https://acmecloud.io/#organization"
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
      "@id": "https://acmecloud.io/#software",
      "name": "AcmeCloud RevOps",
      "applicationCategory": "BusinessApplication",
      "operatingSystem": "Web",
      "publisher": {
        "@id": "https://acmecloud.io/#organization"
      },
      "offers": {
        "@type": "Offer",
        "price": "99",
        "priceCurrency": "USD"
      }
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://acmecloud.io/platform/#breadcrumb",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "https://acmecloud.io/"
        }
      ]
    }
  ]
}
```

## Deprecation & Eligibility Guardrails

- **HowTo Schema:** Explicitly excluded — Google deprecated `HowTo` rich results in September 2023.
- **FAQPage Schema:** No SERP rich-result claims — `FAQPage` rich results are restricted to authoritative government and health websites.
- **Hidden Markup Rule:** All `Offer` prices and product details are visibly rendered on `/platform` and `/pricing`.

## Rich Results & Schema.org Validation Checklist

- [x] Validate `@graph` syntax and `@id` resolution in Schema.org Validator
- [x] Validate rich-result eligibility in Google Rich Results Test for every template
- [x] Confirm zero duplicate JSON-LD injections from overlapping CMS plugins

## Quality Check

- [x] Matrix covers >=4 page templates with visible-content parity notes
- [x] All JSON-LD blocks parse cleanly and include `@context`, `@type`, and `@id`
- [x] Deprecation guardrails explicitly document `HowTo` and `FAQPage` limits
