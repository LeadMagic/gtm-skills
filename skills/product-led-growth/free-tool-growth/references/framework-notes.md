# Free Tool Growth — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented PLG and SEO methodologies. Authors, books, and companies are cited for educational reference only and do not imply endorsement.

## 1. Dharmesh Shah & Brian Halligan / HubSpot — Free-Tool Acquisition Flywheel

**Core Premise:** HubSpot's *Website Grader* (launched 2006) graded millions of domains for free, diagnosing SEO, speed, and mobile gaps—then positioned HubSpot as the natural remedy.
- **Instant Diagnostic:** Input 1 field (URL/domain/email) → get a 0–100 score in <15 seconds.
- **Problem-to-Product Bridge:** Every red diagnostic item links directly to the product module that fixes it.

## 2. Rand Fishkin — Link-Worthy Free Tools & Audience Flywheels

**Core Premise:** Editorial links and word-of-mouth flow to *utility*, not promotional blog posts.
- **Criteria for Link-Worthiness:** Solves a tedious calculation, formatting, or verification step; requires zero login; produces a shareable result URL or badge.

## 3. Eli Schwartz — *Product-Led SEO*

**Core Premise:** Build pages where the *product/tool itself* satisfies the search query:

| Element | Requirement |
|---|---|
| **URL & Indexation** | Clean subfolder `/tools/<tool-name>` (not a disconnected subdomain) to pass domain authority |
| **Above-the-Fold UX** | Interactive tool immediately usable above the fold; FAQ + methodology below |
| **Schema & Links** | `SoftwareApplication` JSON-LD + internal links from top-10 commercial/blog pages |

## 4. Worked Hypothetical Example: Email Deliverability SaaS

- **Candidates Scored:** (1) *SPF/DKIM/DMARC Record Grader* (`Total: 23/25`), (2) *Cold Email Subject Line Length Checker* (`Total: 16/25`), (3) *SDR Quota Calculator* (`Total: 14/25`).
- **Selected Tool:** *SPF/DKIM/DMARC Record Grader* at `/tools/dmarc-checker`.
- **CTA Bridge:** Ungated instant DNS grade + copy-paste TXT fix; soft-gated "Monitor my domain weekly for blacklist/DMARC drift" → routes to 1-click Google SSO trial signup.
- **Governance:** Eng Owner: *Growth Pod Lead*; GTM Owner: *Head of Growth*; API cost cap: `$150/mo`; Deprecation trigger: `<1,000 monthly checks or <15 trial signups/mo at Month 6`.
