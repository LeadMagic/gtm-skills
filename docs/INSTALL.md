# Install GTM Agent Skills

GTM Skills follows the [Agent Skills specification](https://agentskills.io/specification). The generated README and `skills.lock` contain the exact current catalog count; installation commands discover skills from the folders on disk. Curated role bundles live in `scripts/bundles.json` as the single source of truth. Repository-level reference sources are materialized into the skills that use them, so an installed skill does not depend on the rest of the checkout.

## Universal `npx skills` (fastest install)

```bash
# Interactive install from skills.sh
npx skills add LeadMagic/gtm-skills

# Install specific skills to specific coding agents
npx skills add LeadMagic/gtm-skills -s gtm-context-bootstrap,ai-visibility-audit -a claude-code,cursor
```

## Interactive wizard (local checkout)

Clone the repository and run the zero-dependency wizard (`Python 3` stdlib only):

```bash
gh repo clone LeadMagic/gtm-skills
cd gtm-skills
./install.sh
```

The wizard walks through **29 agent targets**, `project` vs `user` scope, and curated role/bundles (`scripts/bundles.json`), categories, keyword search, individual skills, or the full catalog. It prints an exact plan with collision counts, asks before writing, and skips existing folders unless `--force` is passed. When `gh skill` is available (`gh skill --help` succeeds) and `--no-gh` is not set, it uses `gh skill install`; otherwise (or with `--no-gh`) it uses a built-in copy path that preserves executable `scripts/` permissions.

## Scriptable CLI flags

Every wizard choice has a flag, so `./install.sh` (or `python3 scripts/install-tui.py`) works non-interactively with `--yes`:

```bash
# Dry-run preview of a role bundle into a project
./install.sh --target claude --scope project --bundle essential \
  --project /path/to/project --dry-run

# Use --role alias for --bundle
./install.sh --target cursor,droid --role sdr-outbound --yes

# Search skills by keyword
./install.sh --search seo

# Apply a selection across two targets (comma-separated or repeatable flags)
./install.sh --target claude,cursor --category foundation,outbound \
  --exclude cold-email-copywriting --project /path/to/project --yes

# Install the entire catalog, replacing existing folders
./install.sh --target codex --all --force --project /path/to/project --yes

# Dependency-free local copy into a custom directory for any tool
./install.sh --target universal --all --dir /path/to/custom/skills --no-gh --yes
```

Selection and safety flags:

- `--target` (repeatable or comma-separated; accepts keys and aliases, or `all`), `--scope project|user`, `--project <path>`.
- `--bundle` / `--role`, `--category`, `--skill`, and `--all` select skills. Repeat or comma-separate any of them.
- `--exclude <name,...>` removes specific skill names from the selection (also useful with `--all`).
- `--dir <path>` installs into an exact directory for every selected target (passes `--dir` to `gh skill` or copies directly). Overrides `--scope` placement.
- `--no-gh` forces the built-in dependency-free copy mode. Older `gh` binaries without `gh skill` automatically fall back to copy mode.
- `--force` replaces existing folders; otherwise existing folders are skipped. `--dry-run` previews without writing; `--yes` skips confirmation.

Discovery and inspection flags (all exit 0 without installing):

| Flag | Output |
|---|---|
| `--list-targets` | All 29 target keys, aliases, `gh_agent` mapping, and project/user paths |
| `--list-categories` | All 25 categories with skill counts |
| `--list-skills` | Every skill as `category/name` |
| `--list-bundles` | Curated role bundles from `scripts/bundles.json` and their member skills |
| `--search <keyword>` | Keyword search across skill slug, category, and description |
| `--json` | Machine-readable JSON installation plan; prints and exits without changing files |
| `--status` | Per-target installed GTM skill counts for the selected scope/`--dir` (also works with `--json`) |

Uninstall selected skills safely (previews the exact folders and requires confirmation or `--yes`; only direct skill folders inside the destination are removed):

```bash
./install.sh --target claude --skill gtm-context --dry-run --uninstall
./install.sh --target claude --skill gtm-context --uninstall --yes
```

## Declarative `gtm-skills.json` (`--config`)

Check a team config into a repo or dotfiles and apply it with `--config`:

```bash
./install.sh --init-config > gtm-skills.json   # alias: --print-config
./install.sh --config gtm-skills.json --dry-run
./install.sh --config gtm-skills.json --yes
```

Supported JSON keys (CLI flags override config values):

- `targets` (array of target keys/aliases), `scope` (`"project"` or `"user"`), `project` (project directory)
- `dir` (custom destination path string, or `null`), `no_gh` (boolean)
- `bundles`, `categories`, `skills` (arrays of strings), `exclude` (array of skill names to omit), `all` (boolean)
- `force` (boolean)

Example:

```json
{
  "targets": ["claude", "cursor", "windsurf"],
  "scope": "project",
  "bundles": ["startup-essentials"],
  "categories": ["outbound"],
  "skills": [],
  "exclude": ["cold-calling"],
  "all": false,
  "force": false,
  "no_gh": false
}
```

Omit `"project"` (or pass `--project`) so relative discovery folders resolve against the project where you run the installer.

## Local target keys and discovery paths

Project discovery roots match `gh skill install` on `gh` v2.103.3:

| Target key (aliases) | Project discovery root | `gh skill --agent` used by installer |
|---|---|---|
| `claude` (`claude-code`) | `.claude/skills/` | `claude-code` |
| `copilot` (`github-copilot`, `vscode`) | `.agents/skills/` | `github-copilot` |
| `codex` | `.agents/skills/` | `codex` |
| `cursor` | `.agents/skills/` | `cursor` |
| `gemini` (`gemini-cli`) | `.agents/skills/` | `gemini-cli` |
| `opencode` | `.agents/skills/` | `opencode` |
| `windsurf` | `.agents/skills/` | `universal` (Windsurf is not a `gh skill` agent) |
| `goose` | `.goose/skills/` | `goose` |
| `hermes` | `.agents/skills/` | `universal` |
| `universal` (`agents`) | `.agents/skills/` | `universal` |
| `zed` | `.agents/skills/` | `universal` (`zed` is not a `gh skill` agent on v2.103.3) |
| `cline` | `.agents/skills/` | `cline` |
| `roo` (`roo-code`) | `.roo/skills/` | `roo` |
| `amp` | `.agents/skills/` | `amp` |
| `grok` | `.grok/skills/` | `grok` |
| `warp` | `.agents/skills/` | `warp` |
| `pi` | `.pi/skills/` | `pi` |
| `droid` (`factory`, `factory-droid`) | `.factory/skills/` | `universal` |
| `kiro-cli` (`kiro`) | `.kiro/skills/` | `universal` |
| `kilo` (`kilocode`) | `.kilocode/skills/` | `universal` |
| `augment` (`auggie`) | `.augment/skills/` | `universal` |
| `trae` | `.trae/skills/` | `universal` |
| `antigravity` | `.agent/skills/` | `universal` |
| `continue` | `.continue/skills/` | `universal` |
| `qwen-code` (`qwen`) | `.qwen/skills/` | `universal` |
| `kimi-cli` (`kimi`) | `.agents/skills/` | `universal` |
| `devin` | `.devin/skills/` | `universal` |
| `junie` | `.junie/skills/` | `universal` |
| `openhands` | `.openhands/skills/` | `universal` |

Run `./install.sh --list-targets` or `gh skill install --help` for the authoritative list in your environment. Multiple targets that share `.agents/skills` reuse the same destination; the installer deduplicates per target and skips folders that already exist unless `--force` is given.

## Recommended remote path: GitHub CLI (`gh skill`)

If you do not need a local checkout, install directly from GitHub:

### 1. Review before installing

```bash
gh skill preview LeadMagic/gtm-skills foundation/gtm-context-bootstrap
```

### 2. Install the narrowest useful scope

Project scope keeps the skill inside the current repository. Note that `gh skill` places `github-copilot` and most agents in `.agents/skills` at project scope (not `.github/skills`), and places `goose` in `.goose/skills`. `windsurf` is not a valid `--agent`; use `universal` for Windsurf.

```bash
# One skill in the current project
gh skill install LeadMagic/gtm-skills foundation/gtm-context-bootstrap \
  --agent codex --scope project

# Universal directory (works for Windsurf and .agents/skills-compatible agents)
gh skill install LeadMagic/gtm-skills --all \
  --agent universal --scope project

# Every skill for the current user
gh skill install LeadMagic/gtm-skills --all \
  --agent claude-code --scope user
```

### 3. Pin reproducible installs

```bash
gh skill install LeadMagic/gtm-skills foundation/gtm-context-bootstrap \
  --agent codex --scope project --pin <release-tag-or-commit>
```

Without a pin, GitHub CLI resolves the latest tagged release and then the default branch.

### 4. Verify and update

```bash
gh skill list
gh skill update --all
```

After installation, ask the target agent to list available GTM skills and load `using-gtm-skills`.

## Claude Code plugin

The native plugin install exposes the complete repository:

```text
/plugin marketplace add LeadMagic/gtm-skills
/plugin install gtm-skills@gtm-skills
```

Non-interactive CLI equivalent:

```bash
claude plugin marketplace add LeadMagic/gtm-skills --scope user
claude plugin install gtm-skills@gtm-skills --scope user --yes
```

Claude Code supports project skills in `.claude/skills/`, user skills in `~/.claude/skills/`, and plugin-provided skills. Marketplace registration alone does not install the plugin; run both plugin commands, choose the intended `user`, `project`, or `local` scope, and use `/reload-plugins` when Claude Code asks for a reload.

## Curated Claude installer (`cc-gtm`)

For Claude-only selection by category, bundle, or exact skill without `gh`:

```bash
python3 scripts/cc-gtm.py --list
python3 scripts/cc-gtm.py --bundle startup-essentials --dry-run
python3 scripts/cc-gtm.py --skills gtm-context-bootstrap,technical-seo-audit --yes
```

Selected skills are installed under `.claude/skills/<skill-name>/` (or `--project <path>/.claude/skills/`). `./cc-gtm` wraps the same script.

## Maintainer verification

```bash
npm run regenerate
npm run verify
gh skill publish --dry-run
```

`npm run verify` validates every skill and reference, executes every deliverable checker against its unfilled template, verifies the integrity manifest, exercises installer dry-runs (including `--list-targets`, `--json`, `--dir`, and `--config`), runs public-file and public-repo audits, and confirms generated catalogs have no drift.
