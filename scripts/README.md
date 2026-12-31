# Repository Maintenance Scripts

Dependency-free tooling (Node >= 24 and Python 3 stdlib only). All scripts run from a fresh clone without pip or npm runtime installs. Prefer the npm aliases in `package.json` for CI-covered tasks.

## JavaScript scripts (3)

| Script | npm alias | Purpose |
|---|---|---|
| `generate-indexes.js` | `npm run generate-indexes` | Regenerate `README.md`, `AGENTS.md`, `CLAUDE.md`, `taxonomy.csv`, and `.claude-plugin/*` from skills on disk using direct templates |
| `generate-pitfalls-index.js` | `npm run generate-pitfalls` | Aggregate every skill's Common Pitfalls into `references/pitfalls-index.md` |
| `validate-skills.js` | `npm run validate` | Agent Skills + GTM quality bar: frontmatter, strict 500-line limit, authorities, process, artifact triad, hygiene |

`scripts/lib/compatibility.js` exports the single canonical `STANDARD_COMPATIBILITY` string shared by validation and generation.

## Python scripts (all 17)

| # | Script | npm alias | Purpose |
|---|---|---|---|
| 1 | `install-tui.py` | `npm run install:tui` (`install:dry-run`) | Zero-dependency installer for **17 agent targets**: interactive wizard, scripted flags, `gtm-skills.json` (`--config`), `--dir`, `--no-gh`, `--exclude`, `--json`, `--status`, `--uninstall`, and `gh skill` + built-in copy modes |
| 2 | `cc-gtm.py` | `cc:install` (`cc:list`, `cc:dry-run`) | Curated Claude Code selector installing into `.claude/skills/` (also wrapped by root `cc-gtm`) |
| 3 | `generate-skills-lock.py` | `check:lock` (`--check`) | Generate or verify the SHA-256 inventory (`skills.lock`) for every packaged skill file |
| 4 | `audit-artifacts.py` | `check:artifacts` | Verify artifact triad ownership, minimum substance, portability, and executable checker permissions |
| 5 | `audit-checkers.py` | `check:checkers` | Execute every skill-local deliverable checker and reject unfilled-template false positives |
| 6 | `audit-gtm-coverage.py` | `check:coverage` | Verify mapped core GTM capabilities and expert authorities remain covered |
| 7 | `audit-references.py` | `check:references` | Verify cross-reference links resolve and respect skill-local vs shared reference rules |
| 8 | `materialize-shared-references.py` | `check:portable` (`--check`) | Copy shared root `references/` dependencies into owning skills and verify generated copies are current |
| 9 | `public-repo-audit.py` | `check:public` | Public hygiene, required files, URL allowlist, count/lock consistency, least-privilege permissions, and workflow anti-hijacking checks (SHA pinning, no `pull_request_target`, `persist-credentials: false`, no write perms) |
| 10 | `check-public-files.py` | `check:public-files` | Scan tracked and untracked non-ignored files for private keys, tokens, and committed `.env` files without printing secret values |
| 11 | `strip-commit-trailers.py` | (git hooks) | Define `is_blocked_trailer()` and strip AI agent `Co-authored-by:`, `Made with`/`Generated with`, and bot `Signed-off-by:` trailers from commit message files while keeping human co-authors |
| 12 | `check-commit-attribution.py` | `check:attribution` | Import `is_blocked_trailer()` from `strip-commit-trailers.py`, report local `user.name`/`user.email`/`core.hooksPath`, and fail if branch commits contain agent trailers |
| 13 | `sync-execution-artifacts.py` | `sync:artifacts` | Ensure `## Execution Artifacts` lists the standard artifact triad |
| 14 | `fix-decoration-authority.py` | `fix:authority` | Replace generic authority filler with substantive `Authoritative Foundations` bullets |
| 15 | `fix-weak-skill-artifacts.py` | `fix:artifacts` | Add missing `framework-notes.md` / `output-template.md` and expand thin framework notes |
| 16 | `harden-check-output.py` | `harden:checkers` | Idempotently repair legacy checkers that accept their own unfilled templates |
| 17 | `batch-add-execution-artifacts.py` | — | One-off batch helper for adding `## Execution Artifacts` sections to skills missing them |

## Shell scripts and helpers

| Script | Purpose |
|---|---|
| `regenerate.sh` | Regenerate every artifact listed in `scripts/generated-artifacts.txt` (invoked by `npm run build` / `regenerate`) |
| `check-generated.sh` | Regenerate and fail if any manifest artifact's git hash changed (`npm run check:generated`) |
| `setup-githooks.sh` | Set `core.hooksPath=.githooks` and mark hook scripts executable (`npm run hooks:install`) |
| `generate-skills-lock.sh` | Thin shell wrapper around `generate-skills-lock.py` |
| `lib/generated-artifacts.sh` | Shared bash helpers (`read_generated_artifacts`) that parse `scripts/generated-artifacts.txt` |
| `../install.sh` | Root wrapper exec'ing `python3 scripts/install-tui.py "$@"` |
| `../cc-gtm` | Root bash wrapper for `scripts/cc-gtm.py` |
| `../.githooks/prepare-commit-msg`, `../.githooks/commit-msg` | Hook entrypoints running `strip-commit-trailers.py` before a commit is recorded |

## Common Workflows

Regenerate everything after changing skills:

```bash
npm run regenerate
```

Validate before a PR or release (same gate CI runs, plus publish dry-run):

```bash
npm run verify
gh skill publish --dry-run
```

## Rules

- Generated files must never be hand-edited; rerun `npm run regenerate` instead.
- No runtime dependencies and no telemetry. Scripts must work from a fresh clone with only Node and Python installed.
- Workflows are read-only: action SHAs pinned with tag comments, `persist-credentials: false`, and catalog updates delivered via `regeneration.patch` artifacts.
