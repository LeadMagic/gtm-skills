# Schema Markup Blueprint: acmecloud.io

**Owner:** Nina Patel
**Date:** 2026-11-12
**Primary Domain:** https://acmecloud.io

## Page-Type to Schema Eligibility Matrix

| Page Template | URL Pattern | Primary Schema Type(s) | Supporting Nodes | Rich Result Eligible? | Visible-Content Parity Check |
|---|---|---|---|---|---|
| Homepage | `/` | `Organization`, `WebSite` | `sameAs` | Logo | Matches footer |
| Product | `/platform` | `SoftwareApplication` | `Offer` | Yes | Matches pricing card |
| Blog | `/blog/*` | `Article` | `Person` | Yes | Matches author bio |
| Video | `/resources/*` | `VideoObject` | `Organization` | Yes | Matches embed |

## Entity @id Linking Architecture

- **Organization `@id`:** `https://acmecloud.io/#organization`

## JSON-LD Implementation Blocks

### Block 1: Broken JSON Syntax

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://acmecloud.io/#organization",
  "name": "AcmeCloud",
  "url": "https://acmecloud.io/",
}
```

### Block 2: Missing Required Fields

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "@id": "https://acmecloud.io/#software"
}
```

## Deprecation & Eligibility Guardrails

- **HowTo Schema:** Deprecated in 2023.
- **FAQPage Schema:** Restricted to gov/health.

## Rich Results & Schema.org Validation Checklist

- [x] Run Schema.org Validator

## Quality Check

- [x] Invalid JSON-LD fixture
