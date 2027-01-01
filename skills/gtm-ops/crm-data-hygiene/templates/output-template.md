# CRM Data Hygiene & Deduplication Plan: [Company or CRM]

**Owner:** [Owner Name]
**Date:** [YYYY-MM-DD]
**Target CRM:** [Salesforce / HubSpot / Attio]

## Six-Dimension Data Quality Baseline

| Dimension | Definition | Current Baseline (%) | Target (%) | Primary Remediation |
|---|---|---|---|---|
| Completeness | [% of required routing/ICP fields populated] | [XX%] | [>=95%] | [Enrichment + form validation] |
| Uniqueness | [1 - duplicate rate on Accounts & Contacts] | [XX%] | [>=98%] | [Deterministic + fuzzy dedupe] |
| Consistency | [Parity between CRM, Billing, and Warehouse] | [XX%] | [>=99%] | [Reverse-ETL reconciliation] |
| Accuracy | [Verified emails, active titles, valid domains] | [XX%] | [>=95%] | [90-day verification cadence] |
| Timeliness | [% of active records refreshed within SLA] | [XX%] | [>=90%] | [Quarterly + trigger refresh] |
| Validity | [Conformance to ISO country, E.164 phone, picklists] | [XX%] | [>=99%] | [Ingest normalization rules] |

## Deterministic & Fuzzy Deduplication Rules

- **Deterministic Auto-Merge (Accounts):** [Exact normalized `canonical_domain`, stripping `www.` and protocols; exclude freemail domains]
- **Deterministic Auto-Merge (Contacts/Leads):** [Exact `lowercase(trim(email))`]
- **Fuzzy Human-Review Queue:** [Normalized company name (strip `Inc.`, `LLC`, punctuation) + Country/State with similarity >= 0.90]
- **Master Survivor Selection Rule:** [Record with open Opportunity > highest activity count > earliest Created Date]

## Field-Level Survivorship Precedence Matrix

| Field | Survivorship Rule | Source Precedence Order | Lock / Protection Rule |
|---|---|---|---|
| `Account Owner` | [Active Opp Owner Wins] | [Open Opp Owner > Recent Activity > Earliest] | [Never overwrite via enrichment] |
| `First Touch UTM / Created Date` | [Keep Earliest] | [Earliest non-null timestamp] | [Immutable after initial set] |
| `Industry / Employee Band` | [Highest Authority Wins] | [Billing/Rep Verified > Enrichment > Form] | [Respect `Rep_Verified__c` lock] |
| `Email / Phone` | [Most Recently Verified] | [Verified Bounce-Free > Rep > Form] | [Flag bounced emails] |

## Normalization & Picklist Dictionary

| Field Family | Raw Input Examples | Canonical Standard | Enforcement Mechanism |
|---|---|---|---|
| `Country` | [`US`, `U.S.A.`, `United States`] | [ISO 3166-1 alpha-2 (`US`, `GB`, `CA`)] | [Global picklist + ingest flow] |
| `Job Level / Persona` | [`VP Sales`, `Head of Revenue`, `CRO`] | [`VP / Executive` — `Sales`] | [Regex/lookup mapping table] |
| `Industry` | [`SaaS`, `Software`, `B2B Tech`] | [Standardized 12-value ICP Industry picklist] | [Restricted CRM picklist] |

## Enrichment Guardrails & Merge Rollback Audit Log

- **Automated Enrichment Guardrails:** [Block writes to `Owner`, `Stage`, and `Rep_Verified` fields; reject freemail domains for Account creation]
- **Pre-Merge Backup Snapshot:** [Export full CSV/JSON of all candidate records to immutable storage before batch merge]
- **Merge Audit Log Schema:** [Log `merge_batch_id`, `survivor_id`, `merged_ids`, `executed_by`, `executed_at`, and `rollback_snapshot_uri`]
- **Rollback Procedure:** [Restore merged records from `rollback_snapshot_uri` and re-link child activities using `merge_batch_id`]

## Quality Check

- [ ] All 6 DAMA-DMBOK dimensions scored with baseline and target percentages
- [ ] Deterministic auto-merge keys separated from fuzzy human-review rules
- [ ] Field-level survivorship matrix protects attribution timestamps and rep-owned fields
- [ ] Normalization dictionary covers Country, Persona/Title, and Industry
- [ ] Pre-merge backup snapshot and rollback audit log schema are documented
