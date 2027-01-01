# AI Visibility Audit — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented frameworks and research. Company and researcher names are cited solely for educational reference.

## 1. Rand Fishkin & Amanda Natividad (SparkToro) — AI Visibility & Brand Mention Research

**Core Premise:** Large language models synthesize answers from broad web co-occurrence rather than ranking a single page by backlink count alone.

### Operational Rules for Prompt Panels
- **Sample Size Over Single Prompts:** Because LLM outputs vary across runs and minor phrasing edits, track a standardized panel of 20–50 buyer prompts across categories rather than ad-hoc spot checks.
- **Unbranded Weighting:** Keep at least 70% of the panel unbranded (problem, category, comparison, use-case) so brand-name recall does not mask category invisibility.
- **Third-Party Consensus:** When an engine omits your brand despite strong on-site docs, inspect which listicles, review platforms, and community threads dominate the retrieved citations.

## 2. Kevin Indig (Growth Memo) — AI Search Citation & Traffic Studies

**Core Premise:** Being *mentioned* in an AI answer and being *cited with a clickable link* are distinct behaviors with different pipeline effects.

### Dual-Metric Tracking Matrix
| Metric | Formula | What It Measures | Primary Lever |
|---|---|---|---|
| **Recommendation Share** | `Prompts naming Brand / Total Panel Prompts` | Brand inclusion in the buyer's mental shortlist | Digital PR, reviews, comparison pages |
| **Citation Share** | `Brand URL Citations / Total URL Citations` | Referral traffic and authority attribution | Original research, docs, structured tables |
| **Top-3 Shortlist Rate** | `Prompts where Brand is in top 3 / Total Prompts` | Competitive win likelihood in category queries | Category positioning + third-party proof |

## 3. Michael King (iPullRank) — Query Fan-Out & Relevance Engineering

**Core Premise:** Modern AI search decomposes a complex user prompt into multiple synthetic sub-queries ("query fan-out"), retrieves passages from diverse URLs, and synthesizes a unified answer.

### Diagnostic Workflow
1. Take a high-value prompt where a competitor wins (e.g., *"best SOC 2 compliance automation for Series A fintech"*).
2. Inspect the cited URLs and sub-topics surfaced in the response (e.g., pricing transparency, AWS integration, auditor network, migration timeline).
3. Audit whether your domain has a dedicated, cleanly structured passage answering each fan-out sub-query.

## 4. Google Search Central — AI Features and Your Website

**Core Premise:** Eligibility for Google AI Overviews and AI Mode builds on standard Search fundamentals rather than separate "AI meta tags."

### Technical Readiness Checklist
| Control / Surface | Recommended Posture | Risk if Misconfigured |
|---|---|---|
| `robots.txt` (`Googlebot`) | Allow crawling on all commercial & docs paths | Complete exclusion from AI Overviews |
| `robots.txt` (`OAI-SearchBot`, `PerplexityBot`) | Allow if AI referral visibility is desired | Drops live search citations in ChatGPT/Perplexity |
| `robots.txt` (`GPTBot`, `CCBot`, `Google-Extended`) | Align with legal/IP policy on model training | Often confused with search retrieval bots |
| `/llms.txt` | Concise Markdown index of canonical product, pricing, and docs URLs | Reduces friction for LLM agents and docs crawlers |
| Rendering | Server-side HTML for core copy, pricing tables, and FAQs | Client-only JS hides passages from lightweight fetchers |

## 5. Worked Hypothetical Example (B2B Data Enrichment Platform)

Suppose **AcmeEnrich** (`example.com`) runs a 20-prompt audit across ChatGPT, Perplexity, and Google AI Overviews:
- **Recommendation Share:** 35% (7/20 prompts), behind Competitor A (75%) and Competitor B (55%).
- **Citation Share:** 12% — Perplexity cites AcmeEnrich's API docs twice, but ChatGPT cites a 2023 G2 comparison thread that lists outdated pricing ($499/mo instead of $199/mo).
- **Crawler Finding:** `robots.txt` accidentally blocked `OAI-SearchBot` under a wildcard `GPTBot` rule.
- **Remediation:** Split `OAI-SearchBot` (Allow) from `GPTBot` (Policy-defined), publish `/llms.txt` pointing to `/pricing` and `/docs/api`, and update G2 + partner comparison pages to eliminate the $499/mo hallucination.
