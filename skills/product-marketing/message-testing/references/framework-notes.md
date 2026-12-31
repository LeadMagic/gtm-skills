# Message Testing — Framework Notes

> **Attribution & Originality Notice:** Summaries below are original operational syntheses of publicly documented methodologies. Product and company names (CXL, Wynter, MKT1, FletchPMM, Copyhackers) belong to their respective owners and are cited solely for educational reference, not endorsement.

## 1. Peep Laja (CXL / Wynter) — 5-Second Test & ICP Message Testing

**Core Premise:** Most B2B landing pages fail not because of traffic quality, but because buyers cannot decode what the product does, who it is for, and why they should care within seconds.

### Three Independent Evaluation Dimensions
| Dimension | Diagnostic Question | Failure Mode | Remediation |
|---|---|---|---|
| **Comprehension (Clarity)** | What does this product do and for whom? | Abstract category claims, internal jargon, vague verbs | Replace metaphors with concrete workflow + user role |
| **Relevance (Value)** | Does this solve a priority problem I have right now? | Feature-dumping without tying to painful status quo | Lead with the cost of inaction or specific bottleneck |
| **Believability (Trust)** | Do I believe this product can actually deliver the claim? | Superlatives ("10x faster", "AI-powered") without mechanism | Add how-it-works proof, named customer metrics, or UI |

### 5-Second Test Protocol
1. Display only the above-the-fold hero (headline, subhead, primary visual, CTA) for 5 seconds.
2. Hide the screen and capture unprompted recall: *"What does this company sell?"* and *"Who is the target customer?"*
3. Score recall accuracy: if fewer than 75% of verified ICP respondents can accurately state the core capability, do not run paid traffic to the page.

## 2. Emily Kramer (MKT1) — Positioning Process & Story Stack

**Core Premise:** Messaging tests fail when teams test isolated taglines without a coherent underlying Story Stack.

### Story Stack Layers to Audit Before Testing
1. **Audience:** Who is the primary champion vs. economic buyer?
2. **Problem / Status Quo:** What breaks today when they use spreadsheets, legacy tools, or manual workarounds?
3. **Product / Solution:** What is the core product category and primary capability?
4. **Differentiator:** Why is this mechanism structurally better than the alternative?
5. **Proof:** What evidence (customers, benchmarks, architecture) makes the claim credible?

When a test variant underperforms, map the verbatim objection back to the exact Story Stack layer that broke.

## 3. Anthony Pierri & Rob Kaminski (FletchPMM) — Positioning Formula & Segment Framing

**Core Premise:** Positioning choices depend on market maturity.

- **Mature Segment Framing:** Buyers already understand the category and actively compare vendors (e.g., CRM, CI/CD, email verification). Lead with **differentiated use-case or target segment** (*"The X built for Y"*).
- **Immature Segment Framing:** Buyers do not recognize the category name yet. Lead with the **core capability and problem solved**, not an invented category label.
- **Single-Axis Testing Rule:** Never change audience, capability, and differentiator in the same variant. Isolate one axis per cell so the test yields a clean causal signal.

## 4. Joanna Wiebe (Copyhackers) — Voice-of-Customer (VoC) Message Mining

**Core Premise:** Great copy is assembled from customer language, not invented in a brainstorm.

### VoC Coding Taxonomy
| Tag | Signal to Extract | Where to Find It |
|---|---|---|
| `PAIN` | Exact words describing frustration, wasted hours, or embarrassment | Gong/Chorus calls, 2–4 star G2 reviews |
| `OUTCOME` | Specific state change the buyer wants to achieve | Closed-won notes, onboarding kickoffs |
| `TRIGGER` | Event that forced them to look for a tool *this quarter* | First-call discovery transcripts |
| `OBJECTION` | Reason they doubted the product would work for their stack | Closed-lost notes, support tickets |

Use verbatim `PAIN` and `OUTCOME` phrases in Variant headlines, and address `OBJECTION` phrases directly in subheads or proof blocks.
