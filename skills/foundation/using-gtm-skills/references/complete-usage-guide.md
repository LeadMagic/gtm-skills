# GTM Skills — Complete Usage Guide

> Quick-start router for the **226-skill, 25-category** GTM Skills library. For full installation instructions see `docs/INSTALL.md`, for repository overview see `README.md`, and for legal/compliance boundaries see `docs/LEGAL_AND_COMPLIANCE.md` in the repository root.

---

## 1. Installation Overview

### Claude Code Marketplace
```text
/plugin marketplace add LeadMagic/gtm-skills
/plugin install gtm-skills@gtm-skills
```

### Portable Agent Skills CLI (`gh skill`)
```bash
gh skill install LeadMagic/gtm-skills --all --agent codex --scope user
gh skill install LeadMagic/gtm-skills foundation/pricing-strategy --agent github-copilot --scope project
```

### Local Installer (`install.sh` / `scripts/install-tui.py`)
```bash
./install.sh --target codex --scope project
./install.sh --target claude --scope user
./install.sh --target all --dry-run
```

---

## 2. How Progressive Disclosure Works

Every skill lives at `skills/<category>/<skill-name>/SKILL.md` with supporting `references/`, `templates/`, `scripts/`, and `assets/` inside its folder:
1. **Discovery:** Agents read YAML frontmatter (`name`, `description`, `compatibility`, `metadata`) to select the narrowest matching skill.
2. **Execution:** The agent loads `SKILL.md` only when activated, then opens `references/` or `templates/` on demand.
3. **Verification:** Each skill includes `scripts/check-output.py` to validate required deliverable sections.

---

## 3. Core Multi-Skill Workflows

| Goal | Recommended Skill Sequence |
|---|---|
| **Bootstrap GTM Context** | `gtm-context-bootstrap` → `gtm-context` → `icp-targeting-tiers` → `positioning-messaging` |
| **Launch Cold Outbound** | `domain-infrastructure` → `email-deliverability` → `list-building` → `cold-email-strategy` → `cold-email-copywriting` → `sending-platforms` |
| **Enrich & Verify Leads** | `lead-finding` → `lead-enrichment` → `contact-verification` → `clay-toolkit` |
| **Inbound & Speed-to-Lead** | `website-visitor-identification` → `inbound-triage` → `lead-routing` → `mql-nurture` |
| **Sales Execution & RevOps** | `pipeline-management` → `meeting-prep` → `deal-desk` → `sales-coaching` → `crm-toolkit` |
| **SEO & AI Search (AEO/GEO)** | `technical-seo-audit` → `seo-strategy` → `pillar-pages` → `aeo-strategy` → `faq-seo` |
| **PLG & Lifecycle** | `tracking-plan` → `event-analytics` → `onboarding-sequences` → `lifecycle-drips` → `churn-prediction` |
| **Founder / Early-Stage** | `solo-founder-gtm` → `pricing-strategy` → `fundraising-strategy` → `data-privacy-compliance` |

---

## 4. Catalog & Reference Indexes

- **Master skill index:** `references/skill-index-master.md`
- **Lifecycle router:** `references/lifecycle-skill-index.md`
- **Expert & framework directory:** `references/experts.md`
- **Pitfalls index:** `references/pitfalls-index.md`
- **Category taxonomy:** `taxonomy.csv`

---

## 5. Validation & Integrity Checks

Run read-only validation before proposing changes:

```bash
node scripts/validate-skills.js
npm run check
npm run verify
```

`skills.lock` verifies SHA-256 integrity across all skill entrypoints and packaged artifacts. Never hand-edit generated catalog files (`README.md`, `AGENTS.md`, `CLAUDE.md`, `taxonomy.csv`, `skills.lock`).

---

## 6. Compliance & Operational Guardrails

All playbooks, templates, and scripts are provided **as-is** for informational purposes only and do **not** constitute legal, tax, financial, or compliance advice. Before running outbound, enrichment, tracking, call-recording, or AI automation workflows, review applicable rules in `docs/LEGAL_AND_COMPLIANCE.md` (in the repository root) and consult qualified counsel.
