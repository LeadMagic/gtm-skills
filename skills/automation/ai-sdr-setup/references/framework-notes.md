# AI SDR Setup — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Anthropic tool-use guardrails, ColdIQ signal-to-action routing, Winning by Design Bowtie, and Justin Michael's Sales Borg semi-automation model.

## 1. Human+Machine Division (Justin Michael — Sales Borg & Semi-Automation Ceiling)

AI SDRs fail when deployed as unconstrained autonomous reps. Enforce the **Semi-Automation Split**:

| Workflow Step | Machine Responsibility | Human Responsibility | Guardrail |
|---|---|---|---|
| **Signal & Research** | Aggregate funding, hiring, tech-stack, job-change signals | Approve signal-to-segment ICP rules | Zero unverified enrichment fields in copy |
| **Message Drafting** | Generate signal-referenced first draft | Week-1 100% send approval; spot-check 20% thereafter | Block generic flattery & hallucinated case studies |
| **Reply Handling** | Classify intent (Positive / Objection / OOO / Unsub) | Handle all positive, pricing, legal, and referral replies | Hard-stop AI auto-reply on any multi-question thread |
| **CRM & Suppression** | Log touches, enforce DNC/opt-out lists | Own stage progression & AE handoff | Global suppression check prior to every send |

## 2. Pilot Scope & Kill Gates (11x / Artisan / AiSDR / Jason AI)

Never launch an AI SDR across your entire TAM on Day 1:

| Pilot Gate | Minimum Sample | Pass Threshold | Kill / Pause Trigger |
|---|---|---|---|
| **Deliverability Health** | First `500` sends | Bounce `< 2.0%`, spam `< 0.1%` | Pause immediately if bounce `> 3.0%` |
| **Draft QA Score** | `50` sampled drafts | `>= 90%` factual accuracy, zero banned claims | Halt auto-send until prompt/data fixed |
| **Positive Reply Rate** | `1,000` delivered contacts | `>= 1.2%` positive/meeting-intent reply | Rewrite signal-angle if `< 0.5%` |

## 3. ColdIQ Deterministic Signal-to-Action Routing

Route observed signals into constrained, pre-approved playbooks rather than open-ended prompts:
- **Job Change (Champion):** Route to 3-step warm-alumni sequence with AE CC'd.
- **Hiring Surge (`>= 3` ICP roles):** Route to capacity/efficiency angle referencing exact open reqs.
- **Pricing/Docs Intent:** Route to human SDR within `< 15 min`—do not leave high-intent inbound solely to async AI cadences.
