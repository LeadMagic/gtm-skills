# AI Visibility Audit: [Company or Brand Name]

**Owner:** [Owner Name]
**Audit Date:** [YYYY-MM-DD]
**Primary Domain:** [https://example.com]
**Engines Audited:** [ChatGPT, Perplexity, Google AI Overviews, Gemini, Claude]

## Executive Baseline & Share-of-Model

- **Total Buyer Prompts Tested:** [N prompts across N engines]
- **Brand Recommendation Share:** [XX%] ([N/Total] prompts)
- **Brand Citation Share:** [XX%] ([N/Total] cited URLs)
- **Top Competitor Benchmarks:** [Competitor A: XX% | Competitor B: XX% | Competitor C: XX%]
- **Primary Diagnosis:** [Summarize whether the gap is brand mention scarcity, missing fan-out passages, or crawler blocks]

## Buyer Prompt Panel

| ID | Stage | Prompt | ChatGPT | Perplexity | Google AI Overviews | Claude / Gemini | Brand Status |
|---|---|---|---|---|---|---|---|
| P01 | Discovery | [Prompt 1] | [Mentioned/Cited/None] | [Mentioned/Cited/None] | [Mentioned/Cited/None] | [Mentioned/Cited/None] | [Rec + Cite / Gap] |
| P02 | Discovery | [Prompt 2] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P03 | Discovery | [Prompt 3] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P04 | Comparison | [Prompt 4] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P05 | Comparison | [Prompt 5] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P06 | Comparison | [Prompt 6] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P07 | Pricing | [Prompt 7] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P08 | Integration | [Prompt 8] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P09 | Use Case | [Prompt 9] | [Result] | [Result] | [Result] | [Result] | [Status] |
| P10 | Security | [Prompt 10] | [Result] | [Result] | [Result] | [Result] | [Status] |

## Citation vs. Recommendation Gap

- **Recommended Without Citation (Fix Attribution):** [List prompts where brand is named but third-party sites get the link]
- **Cited Without Recommendation (Fix Positioning):** [List prompts where docs/blog are cited as data, but brand is omitted from shortlist]
- **Query Fan-Out Sub-Topics Owned by Competitors:** [List missing sub-topic pages such as pricing tiers, SOC 2, or specific integrations]

## AI Crawler & llms.txt Readiness

| Crawler / Asset | Role | Current Status | Recommended Action |
|---|---|---|---|
| `OAI-SearchBot` | ChatGPT live search retrieval | [Allow / Disallow / Unspecified] | [Keep Allowed for search citations] |
| `GPTBot` | OpenAI model training | [Allow / Disallow / Unspecified] | [Align with legal/IP policy] |
| `PerplexityBot` | Perplexity index & citations | [Allow / Disallow / Unspecified] | [Keep Allowed for referral citations] |
| `ClaudeBot` | Anthropic retrieval & indexing | [Allow / Disallow / Unspecified] | [Verify status and allow docs/product] |
| `Google-Extended` | Gemini training control | [Allow / Disallow / Unspecified] | [Document policy; separate from Googlebot] |
| `/llms.txt` | Curated LLM Markdown index | [Present / Missing / Stale] | [Publish or refresh canonical links] |

## Hallucination & Source-Correction Map

| Priority | Observed Hallucination / Misattribution | Engine(s) | Root Retrieved Source URL | Corrective Action & Owner |
|---|---|---|---|---|
| P0 | [Inaccurate pricing, tier, or capability claim] | [Engines] | [Retrieved URL] | [Exact update + Owner] |
| P1 | [Outdated integration or competitor comparison] | [Engines] | [Retrieved URL] | [Exact update + Owner] |

## Quality Check

- [ ] Prompt panel includes at least 10 buyer prompts tested across at least 3 AI engines
- [ ] Share-of-Model metrics separate Recommendation Share from Citation Share
- [ ] AI crawler table distinguishes search/retrieval bots from training bots and checks `llms.txt`
- [ ] Every hallucination maps to a retrieved source URL and remediation owner
