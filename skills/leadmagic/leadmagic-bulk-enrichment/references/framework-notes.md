# Leadmagic Bulk Enrichment — Framework Notes

Operational reference for `leadmagic-bulk-enrichment` in `SKILL.md`. Map each named authority to concrete decision rules, thresholds, and deliverable quality checks rather than citing frameworks as decoration.

## Framework-to-Decision Mapping

### DAMA-DMBOK — Data Quality Management
Bulk enrichment should prioritize the highest-confidence result and avoid duplicate provider spend. Batch design matters because failure recovery is easier when jobs are small enough to rerun safely.
### Data Quality Management — Source, Status, Freshness
Every enriched field needs a status and timestamp. A blank value, failed lookup, risky result, and verified result are different states and should not be collapsed.
### CRM Import Best Practices
CRM imports should be idempotent, mapped to specific fields, and reviewed before overwriting existing values. Bulk jobs should never blindly replace rep-maintained fields.

## Process & Threshold Guardrails

- **Phase 1: Prepare Input File**: Follow the phase sequence and verify inputs before advancing.
- **Phase 2: Configure Batch Size**: Follow the phase sequence and verify inputs before advancing.
- **Phase 3: Process Results by Status**: Follow the phase sequence and verify inputs before advancing.
- **Phase 4: Export to CRM or Sequencer**: Follow the phase sequence and verify inputs before advancing.
- **Phase 5: Monitor Batch Quality**: Follow the phase sequence and verify inputs before advancing.

## Common Pitfalls to Prevent

1. **Uploading a dirty CSV.** Bad inputs create bad matches. Fix: dedupe and normalize before enrichment.
2. **Treating unknown as invalid.** Unknown means no confident result, not bad data. Fix: separate statuses.
3. **Exporting every found record.** Risky/invalid statuses hurt sending. Fix: only eligible statuses enter sequences.
4. **No source fields.** Teams cannot debug data quality later. Fix: write source and timestamp.
5. **Blind overwrite.** Enrichment overwrites rep-maintained CRM data. Fix: field ownership rules.
6. **No batch ledger.** Failed jobs are impossible to replay safely. Fix: log batch ID, record count, status, and retry rule.

## Artifact Quality Criteria

- [ ] Input file has enough identity/company fields
- [ ] Suppression rules are applied before enrichment
- [ ] Batch sizes are safe to retry
- [ ] Every output status has a downstream action
- [ ] CRM writes are idempotent
- [ ] Existing human-owned CRM fields are protected
- [ ] Sequencer export excludes invalid and suppressed records

## Skill-Local Execution Routing

| Need | File | Purpose |
|---|---|---|
| Follow full workflow | `SKILL.md` | Step-by-step process and decision gates |
| Draft deliverable | `templates/output-template.md` | Required sections and fillable fields |
| Validate deliverable | `scripts/check-output.py` | Automated structure and completeness check |
| Deep-dive reference | `references/batch-pipeline-spec.md` | Domain reference material |
| Deep-dive reference | `references/gtm-experts-outbound-index.md` | Domain reference material |
| Deep-dive reference | `references/integration-checklist.md` | Domain reference material |
| Deep-dive reference | `references/pat-spielmann-outbound-copy.md` | Domain reference material |
| Deep-dive reference | `references/waterfall-column-spec.md` | Domain reference material |
