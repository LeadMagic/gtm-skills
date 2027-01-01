# Schema Markup Blueprint: acmecloud.io

**Owner:** Nina Patel
**Date:** 2026-11-12
**Primary Domain:** https://acmecloud.io

## Page-Type to Schema Eligibility Matrix

| Page Template | URL Pattern | Primary Schema Type(s) | Supporting Nodes | Rich Result Eligible? | Visible-Content Parity Check |
|---|---|---|---|---|---|
| Homepage | `/` | `Organization` | `sameAs` | Logo | Matches footer |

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

## Deprecation & Eligibility Guardrails

- **HowTo Schema:** Excluded (2023 deprecation).
- **FAQPage Schema:** Restricted to gov/health.

## Rich Results & Schema.org Validation Checklist

- [x] Validate in Google Rich Results Test

## Quality Check

- [x] Only 1 template and 1 JSON-LD block
