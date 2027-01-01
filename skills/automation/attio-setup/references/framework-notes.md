# Attio Setup — Framework Notes

> **Attribution & Originality Notice:** Operational synthesis of Attio's object/list/attribute model, Attio Workflows, and Winning by Design Revenue Architecture.

## 1. Attio Object vs. List Architecture

Attio separates **global canonical objects** (`Companies`, `People`, `Deals`, custom objects) from **process-specific Lists** (e.g., `Outbound Q4`, `PLG PQLs`, `Partner Co-Sell`):

| Concept | Use For | Anti-Pattern (Avoid) |
|---|---|---|
| **Objects (`Companies`, `People`, `Deals`)** | Canonical attributes shared company-wide (`ARR`, `ICP Tier`, `Domain`, `Owner`) | Creating duplicate `Company` attributes per campaign |
| **Lists (Pipeline / Cohort Views)** | Stage-specific workflow attributes (`Outreach Status`, `Pilot Score`, `Renewal Risk`) | Stuffing temporary campaign status fields onto the global `Company` object |
| **Unique Identifiers** | `domains` on `Companies`, `email_addresses` on `People` | Creating records without domain/email dedupe keys |

## 2. Winning by Design Bowtie Stages in Attio

Model full-lifecycle revenue inside Attio `Deals` + `Customer Lifecycle` Lists:
- **Acquisition:** `Discovery` -> `Qualified (SPICED)` -> `Proposal` -> `Negotiation` -> `Closed Won` / `Closed Lost`.
- **Post-Sale Bowtie:** `Onboarding` -> `Adopted (First Value)` -> `Renewal Window (T-90)` -> `Expansion`.
- Enforce **required exit attributes** on stage transitions (`Next Step Date`, `Economic Buyer`, `Quantified Impact`) via Workflow validation alerts.

## 3. Attio Workflows & Enrichment Hygiene

- **Auto-Enrich Gate:** Trigger external enrichment (e.g., LeadMagic) only when `ICP Tier` is `Tier 1` or `Tier 2`—never enrich unvetted inbound spam domains.
- **Sync Ownership:** Mark CRM-synced fields with `source_of_truth` (`Attio_Manual`, `Stripe_Billing`, `Clay_Enrich`) so automated workflows never overwrite AE-entered deal amounts or close dates.

## Operational Audit & Execution Checklist (`attio-setup`)

- **Framework Alignment:** Verify every recommendation, threshold, and metric definition maps directly to industry-standard GTM frameworks rather than ad-hoc intuition.
- **Trigger & Scope Verification:** Confirm the deliverable directly addresses the active operator scenario (**Attio Help Center — Objects, lists, and attributes** — Model standard and custom objects and their attributes before importing; use lists for pipelines and workflows rather than duplicating records.; **Attio — Workflows** — Automate record-change triggers such as enrichment on create, owner assignment, and stage-based tasks inside the CRM.; **Winning by Design — Revenue Architecture** — Bowtie lifecycle model — align sales, marketing, and CS on stage-based outcomes.) and hands off cleanly to `crm-toolkit, crm-integration, pipeline-management, hubspot-setup, salesforce-setup` where cross-functional execution is required.
- **Pre-Ship Quality Gate:** Reject outputs containing unverified claims, missing baseline denominators, placeholder brackets (`[...]`), or qualitative advice without concrete numerical thresholds and owners.
