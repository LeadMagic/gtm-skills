# Changelog

All notable changes to GTM Skills are documented here.

## Unreleased

### Catalog expansion, installer overhaul, README redesign, and CI/security hardening

- Expanded the catalog from **211 to 226 skills across 25 categories** (`1,506` packaged files, `1,066` framework/source assignments, `156` named expert entries), adding 15 high-leverage SaaS and GTM skills with full artifact triads (`SKILL.md`, `references/framework-notes.md`, `templates/output-template.md`, executable `scripts/check-output.py`):
  - **Enterprise sales & presales:** `meddpicc-qualification`, `mutual-action-plans`, `solutions-engineering-pov`
  - **Customer success & retention:** `renewal-and-ndr-management`, `cs-capability-model`
  - **Pricing & monetization:** `usage-based-ai-pricing`
  - **Product marketing, demand & PR:** `analyst-relations`, `category-design-narrative`, `message-testing`, `brand-demand-allocation`, `earned-media-pr`
  - **SaaS product, DevRel & RevOps:** `devrel-strategy`, `product-discovery`, `product-operations`, `revenue-capacity-planning`
- Added 30+ named SaaS & GTM practitioners to `references/experts.md` and expanded `references/gtm-capability-map.json` to 26 auditable capabilities.
- Overhauled `./install.sh` / `scripts/install-tui.py` (zero dependencies) to support **17 coding agent targets** (`claude`, `copilot`, `codex`, `cursor`, `gemini`, `opencode`, `windsurf`, `goose`, `hermes`, `universal`, `zed`, `cline`, `roo`, `amp`, `grok`, `warp`, `pi`), declarative JSON config profiles (`--init-config`, `--config gtm-skills.json`), `--dir`, `--exclude`, `--no-gh`, `--json`, `--list-*`, `--status`, and `--uninstall`, plus 3 new curated starter bundles (`enterprise-deals`, `category-and-pmm`, `saas-company-builder`) synced with `scripts/cc-gtm.py`.
- Upgraded generated `README.md` (`scripts/generate-indexes.js`) with quick-start install workflows, dynamically synced 17-agent target and 14-bundle tables, Start Here router, Security/Integrity/Verification section, and collapsible `<details>` category catalogs.
- Standardized skill `metadata.author` to `jesse`, enforced trailing newlines, balanced template code fences, removed AI-slop terms (`best-in-class`, unsupported `data-driven`), hardened deliverable checkers and `scripts/audit-checkers.py` to reject headings-only hollow skeletons, and added privacy disclaimers where required.
- Hardened GitHub Actions workflows (pinned 40-char commit SHAs including `actions/setup-node` v7.2.0, `persist-credentials: false`, least-privilege `contents: read`, Node 24 JS action runtime, anti-`pull_request_target` CI guard in `scripts/public-repo-audit.py`, and read-only `regeneration.patch` workflow), updated `.github/ISSUE_TEMPLATE/` and `CONTRIBUTING.md`, and enforced clean human commit attribution (`scripts/strip-commit-trailers.py`, `scripts/check-commit-attribution.py`, `.githooks/*`).

## v0.29.0

### Installation, catalog accuracy, and SEO hardening

- Added `gtm-context-bootstrap`, `technical-seo-audit`, `customer-research`, `win-loss-analysis`, and `revenue-forecasting`, bringing the catalog to **211 skills across 25 categories**.
- Added a dedicated Product Marketing category and artifact-first buyer-research, decision-driver, interview, evidence-repository, and revenue-forecast model templates.
- Added missing GTM practitioners Bob Moesta, Chris Spiek, Katelyn Bourgoin, Georgiana Laudi, Claire Suellentrop, Andrew Peterson, Sangram Vajre, Allison Pickens, Dave Kellogg, and Bob Moore; strengthened ABM, Customer Success, partnerships, and forecasting guidance with current public sources.
- Added an auditable core-capability map and CI check so mapped skills and expert authorities cannot silently disappear.
- Rebuilt `./install.sh` as a preview-first selector for targets, scope, bundles, categories, or exact skills; it shows collisions, confirms before writing, and skips existing folders unless `--force` is explicit.
- Aligned Claude Code installation with `.claude/skills` and `~/.claude/skills`, retained the complete-catalog plugin path, and documented plugin scope and reload behavior.
- Rebuilt the public README from the on-disk catalog with exact skill, category, artifact, framework-assignment, and expert-index counts.
- Expanded `skills.lock` to inventory and hash every packaged entrypoint, reference, template, script, and asset, with exact per-kind totals and path-set verification.
- Added an artifact hygiene audit and made the 500-physical-line `SKILL.md` limit a strict, exception-free CI gate.
- Replaced invalid or stale install commands with current `gh skill install` and Claude plugin flows, including preview, scope, pinning, update, and verification guidance.
- Reworked the local installer to install individual skill folders at agent discovery roots, preserve project/user scope, refuse silent replacement, and materialize required shared references.
- Materialized 264 direct shared-reference dependencies into their owning skills so standard one-skill installs remain portable, with generated-copy drift checks in CI.
- Added repository-wide checker execution; all deliverable validators must be executable, return a usage error consistently, and reject their shipped unfilled templates.
- Hardened 24 weak checkers that previously accepted unfilled output templates and normalized executable permissions across the catalog.
- Refactored the two overlong entrypoints into concise progressive-disclosure skills while preserving their full router and cold-email playbooks as on-demand references.
- Fixed the Claude plugin skill root and verified the marketplace manifest in strict mode.
- Added generated-README drift protection and expanded public metadata checks so stale catalog counts fail CI.

### Self-contained skills and source cleanup (2026-09-30)

- Every installed skill is now self-contained: 114 cross-skill `../../` links and repo-root `skills/...` paths were replaced. Shared knowledge files moved to `references/` and are materialized into each skill that uses them; links to sibling skills name the skill instead of a path.
- Materialized references keep links local when the target is bundled in the same skill, instead of always rewriting to GitHub URLs.
- Rewrote Authoritative Foundations for 57 skills that carried generator filler ("Named methodology governing…", "Shapes deliverables for this skill…"), copy-pasted explanations attached to the wrong source, or invented framework names; each now cites real public sources with how they apply. Fixed 107 bullets whose explanation only repeated the source name.
- Rewrote 41 descriptions to state what the skill produces and when to use it, not only trigger phrases. Fixed the duplicated `citation-harvesting` description and duplicate frameworks in `aeo-strategy`, `citation-harvesting`, and `faq-seo`.
- Replaced placeholder "Phase 1…5" lists in 43 framework notes with each skill's actual steps; fixed 26 `related_skills` entries pointing to skills that don't exist.
- Corrected `faq-seo` for Google's August 2023 FAQ rich-result restriction and the IRS worker-classification source in `employment-compliance`.
- `generate-indexes.js` no longer strips the closing quote from descriptions that end in a quoted trigger; `generate-pitfalls-index.js` no longer emits broken `skills/...` links.
- `validate-skills.js` now enforces a "Use when" clause, existing `related_skills`, no duplicate frameworks, no foundation filler or name-echo bullets, and no paths that leave the skill folder.

### Cursor product references (2026-09-30)

Restore Cursor wherever the v0.27.0 rebrand replaced the product name (vibe-coding, vibe-marketing, v0-lander, developer-gtm, headless-support, support-tool-stack, n8n-toolkit, ai-prompts-toolkit, leadmagic-mcp, mcp-setup, and install docs). Drop the duplicate `Jesse` compatibility entry and the `.jesse/skills` install target; Cursor installs through `.agents/skills`.

### Public-content privacy review (2026-09-06)

Use synthetic contact examples, remove unnecessary identity and credential-like samples, and clarify publication, attribution, and claims requirements.

### CLI OAuth and email validation guidance (2026-09-06)

Correct CLI OAuth and source-aware email validation guidance; remove unsupported workflow command examples and regenerate the skill catalog.

## v0.27.3 — Weak Skill Artifact Cleanup

- Audited 205 skills for missing or thin artifacts; added `references/framework-notes.md` to 15 skills that had expert refs but no framework index (outbound stack, inbound LinkedIn skills, recruiting, leadership, JOLT).
- Added missing `templates/output-template.md` to `gtm-recruiting`, `gtm-role-descriptions`, `gtm-leadership`, `saas-outcomes`, and `buyer-indecision`.
- Expanded 5 thin framework-notes (`review-platforms`, `gtm-tool-cost-model`, `revenue-team-onboarding`, `founder-comp-playbook`, `strategic-gifting`) with named authority tables and operating rules.
- Upgraded 50 generic batch-generated framework-notes to deep-dive reference indexes with authority routing tables.
- Added `scripts/fix-weak-skill-artifacts.py` and `scripts/fix-decoration-authority.py` for repeatable artifact hygiene.
- Replaced generic "decoration" authority filler in **86 SKILL.md** files with substantive `Authoritative Foundations` bullets tied to named frameworks.
- Wired `framework-notes.md` into Execution Artifacts sections on all touched skills.
- Hardened `scripts/validate-skills.js` to enforce agentskills.io name/description rules plus GTM artifact triad, authority substance, process sections, and Execution Artifacts routing on all **205** skills.
- Added `scripts/sync-execution-artifacts.py`; synced **143** skills to list the standard artifact triad.
- Added `npm run fix:authority`, `fix:artifacts`, `sync:artifacts`; updated CI, `SKILL_AUTHORING.md`, and `QUALITY_BAR.md`.
- Root cleanup: `generate-indexes.js` reads version from `package.json`; `ARCHITECTURE.md` and `CONTRIBUTING.md` synced; `CITATION.cff` and plugin metadata at v0.27.3.

## v0.27.2 — Templates Centralized into Skills

- Moved all shared templates out of `references/templates/` into their owning skills: crisis comms shells → `gtm-leadership`, influencer brief/scorecard → `customer-marketing`, lifecycle dashboard + stage scorecard → `gtm-metrics`, MRR bridge → `saas-metrics-calculator`, budget worksheet → `gtm-spend-management`.
- Moved `references/artifacts/` into skills: GTM metrics scorecard → `gtm-metrics`, ICP tiering cheatsheet → `icp-targeting-tiers` — and wired both into their SKILL.md execution artifacts so the information is discoverable from the skill.
- Rewrote every cross-reference (38 files) to the new skill paths; `references/` now holds shared source/expert references and cross-skill indexes only.
- `skills.lock` regenerated for the updated skill folders.

## v0.27.1 — Quality Bar Docs Cleanup

- Replaced the competitive benchmark notes with neutral quality bar notes: removed the adjacent-repo comparison table and competitive framing from the doc, generators, and generated catalogs.
- Renamed `docs/BENCHMARKS.md` to `docs/QUALITY_BAR.md` and repointed README, AGENTS, CLAUDE, and generator references.
- De-hardcoded the skill/category counts in the quality bar doc; generated catalogs remain the source of truth.

## v0.27.0 — Sales Navigator Prospecting (Morgan J. Ingram / AMP Social)

- Flattened `sequencing-tools/` into `tools/` — six platform sequencer skills (`instantly-sequences`, `smartlead-workflows`, `lemlist-setup`, `salesloft-cadences`, `outreach-sequences`, `hubspot-sequences`) now sit beside `sequencing-toolkit` under one category (24 categories total, 205 skills unchanged).
- Updated automation playbook index, master router, and cross-links to treat sequencers as tool skills, not a separate category.
- Added `sales-navigator-prospecting` skill (inbound) — Morgan Ingram's filter-specific Sales Nav playbook, executive insight+question engagement, saved-search alerts, and 15-minute daily workflow.
- Cross-linked from `social-selling`, `list-building`, `references/experts.md`, and README Start Here / LinkedIn stack.
- Synced stale skill-count references in `using-gtm-skills`, `CONTRIBUTING.md`, and `docs/INTEGRITY.md`.
- **205 skills / 24 categories** — catalog, lockfile, taxonomy regenerated.

## v0.26.1 — LinkedIn Live Strategy (Jessie Lizak / Reveting)

- Added `linkedin-live-strategy` skill (inbound) with Jessie Lizak's Reveting playbook — weekly livestream content engine, WinsDay model, repurposing flywheel, and relationship-first Live execution.
- Cross-linked from `linkedin-algorithm`, `social-selling`, `founder-brand`, `social-media-strategy`, and `references/experts.md`.
- **204 skills / 25 categories** — catalog, lockfile, and taxonomy regenerated.

## v0.26.0 — Toolkit Flattening, Reference Repair, and Validation/CI Hardening

- **203 skills / 25 categories** — catalog, lockfile, taxonomy, and public metadata synced to disk.
- Added the `linkedin-algorithm` skill (Richard van der Blom's LinkedIn algorithm research) and an Adam Robinson founder-brand playbook under `founder-led/founder-brand`, with cross-links from social-selling and social-media-strategy.
- Added Lars Nilsson ABSD, Tito Bohrt SDR science, Leslie Venetz buyer-first outbound, `developer-gtm`, and Plain BYOAI headless-support stack documentation.
- Flattened the grouped `tools/clay/*` and `tools/crm/*` toolkit skills to the documented `skills/<category>/<skill>/SKILL.md` depth (`clay-toolkit`, `clay-loops-toolkit`, `crm-toolkit`) and rewrote every repo path that referenced the old grouped layout.
- Repaired broken cross-skill references across SKILL.md and artifact files; extended `audit-references.py` to scan `references/` and `templates/`.
- Hardened `scripts/validate-skills.js` to enforce flat skill depth, require `name` to equal the directory, and verify resolvable reference targets.
- Added `scripts/generated-artifacts.txt`, `regenerate.yml` (auto-commit catalogs on `main`), and `npm run verify` as the full quality gate.
- Auto-generate `references/skill-index-master.md`; fixed Authority Catalog aggregation in `generate-indexes.js`.
- README public links, agent-skills directory listing table, and GitHub repository metadata updated for discoverability.

## v0.25.0 — Design Expansion, Source Standards, and Benchmark Hardening

- Added 29 public-safe design skills from the local design stack: typography, color systems, frontend design, shadcn/ui, data visualization, charts, mobile, dashboards, animation, social publishing, diagrams, critique, and reference-design-contract workflows.
- Expanded the design category and regenerated README, AGENTS, CLAUDE, taxonomy, plugin metadata, and lockfile for 202 marketplace-discoverable skills across 25 categories.
- Removed the `ai-agents` category; agent implementation guidance lives under `automation/` and `tools/` skills.
- Added public source/authority standards and quality bar notes.
- Replaced generic skill descriptions with artifact-specific trigger descriptions across foundation, analytics, founder-led, and prospecting skills.
- Rebuilt corrupted framework sections so source lists no longer include checklist/output placeholders.
- Replaced weak/internal-sounding source labels with named public authorities and platform guidance.
- Fixed stale catalog count references and kept non-design skills aligned to progressive-disclosure expectations.

## v0.24.0 — Public Repository Polish

- Added high-end public repository infrastructure: SECURITY, CONTRIBUTING, governance, code of conduct, citation metadata, editor config, Dependabot, and docs.
- Upgraded generated README/AGENTS/CLAUDE surfaces for public adoption, integrity verification, and contribution pathways.
- Added architecture, authoring, integrity, and release-process documentation.
- Updated GitHub repository metadata and topics for discoverability.
- Preserved 189 marketplace-discoverable skills with CI validation and publish dry-run.

## v0.23.0 — Marketplace Discovery Cleanup and Docs Sync

- Flattened tool skills so all 189 skills are discoverable by agentskills.io-compatible tooling.
- Regenerated README, AGENTS, CLAUDE, taxonomy, plugin metadata, and lockfile from disk.
- Added lock generator and CI drift checks.
- Split oversized skills into references for progressive disclosure.
- Verified `npm run check`, `gh skill publish --dry-run`, and release publish.

## v0.22.0 — Artifacts, Installer, and Framework Hardening

- Added installer and artifact hardening for supported agent systems.
- Strengthened tool skill support files.
- Improved framework and validator coverage.

## v0.21.0 — Strict Skill Quality Gate

- Added strict validation for skill metadata, descriptions, line counts, and quality gates.
- Expanded deep content coverage and generated artifacts.
