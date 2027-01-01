# Schema Markup Blueprint: acmecloud.io

**Owner:** Nina Patel
**Date:** 2026-11-12
**Primary Domain:** https://acmecloud.io

## Page-Type to Schema Eligibility Matrix

| Page Template | URL Pattern | Primary Schema Type(s) | Supporting Nodes | Rich Result Eligible? | Visible-Content Parity Check |
|---|---|---|---|---|---|
| Homepage | `/` | `Organization` | `sameAs` | Logo | Matches footer |
| Product | `/platform` | `SoftwareApplication` | `Offer` | Yes | Matches pricing |
| Blog | `/blog/*` | `Article` | `Person` | Yes | Matches author |
| Video | `/resources/*` | `VideoObject` | `Organization` | Yes | Matches embed |

## Entity @id Linking Architecture

- **Organization `@id`:** `https://acmecloud.io/#organization`

## JSON-LD Implementation Blocks

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://acmecloud.io/#organization",
  "name": "AcmeCloud",
  "url": "https://acmecloud.io/"
}
```

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://acmecloud.io/#website",
  "name": "AcmeCloud",
  "url": "https://acmecloud.io/"
}
```

## Deprecation & Eligibility Guardrails

- **General Rule:** Deploy all schema types for maximum rich snippets across SERPs.

## Rich Results & Schema.org Validation Checklist

- [x] Run validator

## Quality Check

- [x] Missing HowTo and FAQPage deprecation guardrails
