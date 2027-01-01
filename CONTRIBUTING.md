# Contributing to GTM Skills

Thanks for improving GTM Skills. This repo is a public, operator-grade skill library for AI agents. Contributions are welcome when they make the library more useful, more accurate, or easier to install.

## What We Accept

- New skills that produce concrete artifacts: playbooks, templates, workflows, scorecards, scripts, dashboards, or QA checklists.
- Improvements to existing skills: clearer triggers, stronger frameworks, better output formats, better failure modes.
- Documentation fixes: install paths, compatibility notes, troubleshooting, examples.
- Validator, installer, CI, and lockfile improvements.
- Public vendor/tool guidance that works without requiring one paid platform.

## What We Reject

- Generic "best practice" content without named sources or real operating detail.
- Thin skills that duplicate existing coverage.
- Vendor-only docs that read like a catalog entry.
- Private/internal implementation details, credentials, customer data, private infrastructure, or private community references.
- Analytics/tracking SDK additions. This repo has no runtime telemetry.

## Skill Quality Bar

Every skill must include:

1. `SKILL.md` with valid YAML frontmatter.
2. `name` matching the directory name.
3. `description` under 1024 characters that says what the skill does and when to use it.
4. Named authorities/frameworks in metadata or the body.
5. Trigger phrases under "When to Use".
6. Step-by-step process.
7. Output format the agent can actually produce.
8. Quality checks and common pitfalls.
9. Related skills.
10. **Artifact triad** on every skill: `references/framework-notes.md`, `templates/output-template.md`, `scripts/check-output.py`.
11. `## Execution Artifacts` listing all three paths above.
12. Support files in `references/`, `templates/`, `scripts/`, or `assets/` when the skill has long tables, reusable artifacts, or deterministic checks.

See `docs/SKILL_AUTHORING.md` and `docs/QUALITY_BAR.md` for the full standard.

## Local Validation

Install the repo-managed git hooks once after cloning (`npm run hooks:install` or `bash scripts/setup-githooks.sh`). This sets `core.hooksPath=.githooks` so local commits strip AI agent trailers and pass the attribution check.

Run the full validation gate before opening a PR:

```bash
npm run regenerate              # rebuild catalogs + skills.lock from disk
npm run verify                  # npm run check + check:generated (drift gate)
gh skill publish --dry-run
```

`npm run check` runs the agentskills.io + GTM validator (`scripts/validate-skills.js`), the artifact and reference audits, the GTM coverage audit, shared-reference portability check, deliverable checker execution, the `skills.lock` check, installer dry-run smoke checks (`check:install`), secret/file safety (`scripts/check-public-files.py`), and the public-repo + workflow anti-hijacking audit (`scripts/public-repo-audit.py`).

Useful focused gates:

```bash
npm run check:public-files      # secret/credential pattern scan on tracked + new files
npm run check:attribution       # verify local git identity/hooks + scan commit messages for AI trailers
python3 scripts/public-repo-audit.py
```

Repair helpers: `npm run fix:authority`, `npm run fix:artifacts`, `npm run sync:artifacts`.

## CI and the `regeneration.patch` workflow

`.github/workflows/regenerate.yml` runs on pushes to `main` (touching `skills/`, `scripts/`, `references/`, or `package.json`) and on manual `workflow_dispatch`. **It never auto-commits to `main`.** It runs with read-only `contents: read` permissions, builds the catalog into `regeneration.patch`, and uploads that patch as the `catalog-regeneration-patch` artifact for maintainer review.

On pull requests, drift fails CI via `npm run check:generated` (inside `npm run verify`). If drift fails:

1. Run `npm run regenerate` locally.
2. Commit the updated generated files (`README.md`, `AGENTS.md`, `CLAUDE.md`, `taxonomy.csv`, `skills.lock`, `references/*index*.md`, `.claude-plugin/*`) in your branch.
3. Push the branch and re-run checks.

## Contributor security and workflow expectations

- Workflows use `contents: read`, pinned 40-character action SHAs, `persist-credentials: false` on `actions/checkout`, and never use `pull_request_target`. Keep it that way; `scripts/public-repo-audit.py` fails the build otherwise.
- Never add `contents: write` or `write-all` permissions to workflows. Changes land through reviewed pull requests.
- Use squash-merge cleanly without AI agent trailers; repo hooks and CI both enforce this.

## Adding a Skill

Use this structure:

```text
skills/<category>/<skill-name>/
├── SKILL.md
├── references/
├── templates/
├── scripts/
└── assets/
```

Do not nest deeper than `skills/<category>/<skill-name>/SKILL.md`. Agentskills marketplace discovery only sees that layout.

## Commit Messages

**Cursor in docs is fine. Agent trailers on commits are not.**

- **OK:** Listing Cursor in skill `compatibility`, install guides, README
  platform tables, and GitHub topics — it is a supported agent runtime.
- **Not OK:** `Co-authored-by:` lines from AI agents (Cursor, Claude, Codex,
  Copilot, Gemini, Windsurf, Devin, Grok, etc.), "Made with …" / "Generated with …"
  footers, or bot `Signed-off-by:` trailers on squash-merge commit messages. Normal
  human `Co-authored-by:` lines are preserved. Agent trailers pollute GitHub
  contributor stats and attribute work to the wrong author.

After cloning, enable repo hooks once:

```bash
bash scripts/setup-githooks.sh
```

Hooks strip agent co-author lines from commit messages automatically. CI also
runs `python3 scripts/check-commit-attribution.py` on every PR.

## Licensing of Contributions

By submitting a pull request or other contribution to this repository, you agree that your contribution is licensed to **Lead Magic Corporation** and downstream users under the same [MIT License](LICENSE) that governs this repository (inbound = outbound). You retain copyright in your original contributions and affirm that you have the right and authority to grant this license without violating any third-party rights or confidentiality obligations. Bot or AI-agent `Signed-off-by:` trailers remain blocked by repo policy.

## Pull Request Checklist

- [ ] `npm run verify` passes.
- [ ] `gh skill publish --dry-run` passes.
- [ ] New/changed skills cite named authorities.
- [ ] Generated files are current: README.md, AGENTS.md, CLAUDE.md, taxonomy.csv, skills.lock, `.claude-plugin/*`.
- [ ] No private/internal details or secrets.
- [ ] No new runtime dependencies unless justified.
- [ ] No telemetry, analytics SDKs, crash-reporting SDKs, or hidden network calls.

## Security and Privacy

Never include secrets, tokens, private customer data, private infrastructure details, or internal operating metrics. If you find sensitive content, report it privately through the process in `SECURITY.md`.
