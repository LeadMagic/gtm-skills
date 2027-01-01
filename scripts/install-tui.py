#!/usr/bin/env python3
"""Preview-first installer for the LeadMagic GTM Agent Skills catalog.

Zero runtime dependencies (Python 3 stdlib only). Supports an interactive
wizard, scripted CLI flags, and declarative JSON config (gtm-skills.json).
Existing folders are skipped by default. ``--force`` is the only path that
replaces an installed folder during install.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
SHARED_REFERENCES = ROOT / "references"
BUNDLES_FILE = Path(__file__).resolve().parent / "bundles.json"


def load_bundles() -> tuple[dict[str, dict], dict[str, str]]:
    """Load curated bundles and alias mapping from scripts/bundles.json."""
    data = json.loads(BUNDLES_FILE.read_text(encoding="utf-8"))
    bundles: dict[str, dict] = {}
    aliases: dict[str, str] = {}
    for entry in data.get("bundles", []):
        bid = entry["id"]
        bundles[bid] = entry
        aliases[bid] = bid
        for alias in entry.get("aliases", []):
            aliases[alias] = bid
    return bundles, aliases


BUNDLE_META, BUNDLE_ALIASES = load_bundles()
BUNDLES: dict[str, tuple[str, ...]] = {
    bid: tuple(spec.split("/")[-1] for spec in entry["skills"])
    for bid, entry in BUNDLE_META.items()
}


@dataclass(frozen=True)
class Target:
    key: str
    label: str
    gh_agent: str | None
    project_path: str
    user_path: str
    notes: str
    aliases: tuple[str, ...] = ()


# Project paths verified against `gh skill install` on gh v2.103.3 and Agent Skills specs.
# Agents without a native `gh skill --agent` value map to `universal` (.agents/skills)
# for gh skill, while local copy mode installs directly to their native discovery folder.
TARGETS: tuple[Target, ...] = (
    Target("claude", "Claude Code", "claude-code", ".claude/skills", "~/.claude/skills", "Claude Code skill discovery folders.", ("claude-code",)),
    Target("copilot", "GitHub Copilot", "github-copilot", ".agents/skills", "~/.copilot/skills", "gh skill installs project skills to .agents/skills.", ("github-copilot", "vscode")),
    Target("codex", "Codex", "codex", ".agents/skills", "~/.codex/skills", "GitHub's Agent Skills installer."),
    Target("cursor", "Cursor", "cursor", ".agents/skills", "~/.agents/skills", "Shared Agent Skills directory."),
    Target("gemini", "Gemini CLI", "gemini-cli", ".agents/skills", "~/.agents/skills", "Shared Agent Skills directory.", ("gemini-cli",)),
    Target("opencode", "OpenCode", "opencode", ".agents/skills", "~/.agents/skills", "Shared Agent Skills directory."),
    Target("windsurf", "Windsurf", "universal", ".agents/skills", "~/.agents/skills", "Uses universal gh agent (.agents/skills); gh has no windsurf agent."),
    Target("goose", "Goose", "goose", ".goose/skills", "~/.config/goose/skills", "gh skill installs project skills to .goose/skills."),
    Target("hermes", "Hermes", "universal", ".agents/skills", "~/.agents/skills", "Universal Agent Skills directory."),
    Target("universal", "Universal Agent Skills", "universal", ".agents/skills", "~/.agents/skills", "Cross-agent .agents/skills standard.", ("agents",)),
    Target("zed", "Zed", "universal", ".agents/skills", "~/.agents/skills", "Maps to universal gh agent (.agents/skills)."),
    Target("cline", "Cline", "cline", ".agents/skills", "~/.agents/skills", "gh skill --agent cline (.agents/skills at project scope)."),
    Target("roo", "Roo Code", "roo", ".roo/skills", "~/.roo/skills", "gh skill --agent roo (.roo/skills).", ("roo-code",)),
    Target("amp", "Amp", "amp", ".agents/skills", "~/.agents/skills", "gh skill --agent amp (.agents/skills)."),
    Target("grok", "Grok", "grok", ".grok/skills", "~/.grok/skills", "gh skill --agent grok (.grok/skills)."),
    Target("warp", "Warp", "warp", ".agents/skills", "~/.agents/skills", "gh skill --agent warp (.agents/skills)."),
    Target("pi", "Pi", "pi", ".pi/skills", "~/.pi/agent/skills", "gh skill --agent pi (.pi/skills at project scope)."),
    Target("droid", "Factory Droid", "universal", ".factory/skills", "~/.factory/skills", "Factory Droid skills (.factory/skills); also reads .agents/skills.", ("factory", "factory-droid")),
    Target("kiro-cli", "Kiro CLI", "universal", ".kiro/skills", "~/.kiro/skills", "Kiro CLI skills (.kiro/skills).", ("kiro",)),
    Target("kilo", "Kilo Code", "universal", ".kilocode/skills", "~/.kilocode/skills", "Kilo Code skills (.kilocode/skills).", ("kilocode",)),
    Target("augment", "Augment Code", "universal", ".augment/skills", "~/.augment/skills", "Augment Code skills (.augment/skills).", ("auggie",)),
    Target("trae", "Trae", "universal", ".trae/skills", "~/.trae/skills", "Trae IDE skills (.trae/skills)."),
    Target("antigravity", "Antigravity", "universal", ".agent/skills", "~/.gemini/antigravity/skills", "Antigravity skills (.agent/skills)."),
    Target("continue", "Continue", "universal", ".continue/skills", "~/.continue/skills", "Continue skills (.continue/skills)."),
    Target("qwen-code", "Qwen Code", "universal", ".qwen/skills", "~/.qwen/skills", "Qwen Code skills (.qwen/skills).", ("qwen",)),
    Target("kimi-cli", "Kimi CLI", "universal", ".agents/skills", "~/.agents/skills", "Kimi CLI uses universal .agents/skills.", ("kimi",)),
    Target("devin", "Devin", "universal", ".devin/skills", "~/.devin/skills", "Devin skills (.devin/skills)."),
    Target("junie", "Junie", "universal", ".junie/skills", "~/.junie/skills", "JetBrains Junie skills (.junie/skills)."),
    Target("openhands", "OpenHands", "universal", ".openhands/skills", "~/.openhands/skills", "OpenHands skills (.openhands/skills)."),
)

_GH_SKILL_AVAILABLE: bool | None = None


def has_gh_skill() -> bool:
    """Return True once per process iff `gh skill` is installed and usable."""
    global _GH_SKILL_AVAILABLE
    if _GH_SKILL_AVAILABLE is None:
        if not shutil.which("gh"):
            _GH_SKILL_AVAILABLE = False
        else:
            probe = subprocess.run(
                ["gh", "skill", "--help"],
                capture_output=True,
                text=True,
                check=False,
            )
            _GH_SKILL_AVAILABLE = probe.returncode == 0
    return _GH_SKILL_AVAILABLE


def discover_catalog() -> dict[str, list[Path]]:
    catalog: dict[str, list[Path]] = {}
    for skill_file in sorted(SKILLS.glob("*/*/SKILL.md")):
        catalog.setdefault(skill_file.parent.parent.name, []).append(skill_file.parent)
    return catalog


def all_skills(catalog: dict[str, list[Path]]) -> list[Path]:
    return [skill for category in sorted(catalog) for skill in catalog[category]]


def parse_csv(values: list[str] | str | None) -> list[str]:
    if values is None:
        return []
    items = values.split(",") if isinstance(values, str) else [part for value in values for part in value.split(",")]
    return [item.strip() for item in items if item and item.strip()]


def resolve_skill_names(names: list[str], catalog: dict[str, list[Path]]) -> list[Path]:
    lookup = {path.name: path for path in all_skills(catalog)}
    unknown = sorted(set(names) - set(lookup))
    if unknown:
        raise SystemExit("Unknown skill(s): " + ", ".join(unknown))
    return [lookup[name] for name in names]


def dedupe(paths: list[Path]) -> list[Path]:
    return list(dict.fromkeys(paths))


def parse_multi_choice(raw: str, labels: list[str]) -> list[str]:
    if raw.strip().lower() == "all":
        return labels
    selected: list[str] = []
    for value in re.split(r"[\s,]+", raw.strip().lower()):
        if not value:
            continue
        if value.isdigit() and 1 <= int(value) <= len(labels):
            label = labels[int(value) - 1]
        else:
            label = next((item for item in labels if item.lower() == value), "")
        if not label:
            raise SystemExit(f"Unknown selection: {value}")
        if label not in selected:
            selected.append(label)
    return selected


def checkbox_menu(title: str, labels: list[str], details: dict[str, str] | None = None) -> list[str]:
    print(f"\n{title} (comma-separated numbers or names; 'all' selects everything)\n")
    for index, label in enumerate(labels, 1):
        suffix = f"  {details[label]}" if details and label in details else ""
        print(f"  [ ] {index:2d}. {label}{suffix}")
    try:
        raw = input("\nSelect: ").strip()
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("\nCancelled.")
    if not raw:
        raise SystemExit("Nothing selected.")
    return parse_multi_choice(raw, labels)


def choose_targets() -> list[Target]:
    details = {target.key: target.notes for target in TARGETS}
    keys = checkbox_menu("1/3 Choose agent targets", [target.key for target in TARGETS], details)
    return [target for target in TARGETS if target.key in keys]


def choose_scope() -> str:
    print("\n2/3 Choose installation scope\n")
    print("  [x] 1. project  Install only in this project (recommended, default)")
    print("  [ ] 2. user     Install for all of your projects")
    raw = input("\nScope [1]: ").strip().lower()
    if raw in ("", "1", "project"):
        return "project"
    if raw in ("2", "user"):
        return "user"
    raise SystemExit(f"Unknown scope: {raw}")


def read_skill_description(skill_dir: Path) -> str:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return ""
    end = text.find("\n---\n", 4)
    if end == -1:
        return ""
    lines = text[4:end].splitlines()
    for idx, line in enumerate(lines):
        if line.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in (">-", ">", "|", "|-"):
                parts = []
                for cl in lines[idx + 1:]:
                    if cl.startswith("  ") or cl.strip() == "":
                        parts.append(cl.strip())
                    else:
                        break
                return " ".join(parts).strip()
            return val.strip("'\"")
    return ""


def search_catalog(query: str, catalog: dict[str, list[Path]]) -> list[tuple[Path, str]]:
    needle = query.strip().lower()
    matches: list[tuple[Path, str]] = []
    for path in all_skills(catalog):
        desc = read_skill_description(path)
        haystack = f"{path.parent.name}/{path.name} {desc}".lower()
        if needle in haystack:
            matches.append((path, desc))
    return matches


def choose_skills(catalog: dict[str, list[Path]]) -> list[Path]:
    total = len(all_skills(catalog))
    print("\n3/3 Choose what to install\n")
    print("  [x] 1. role/bundle Curated role & task-oriented skill libraries (recommended)")
    print("  [ ] 2. categories  One or more complete GTM categories")
    print("  [ ] 3. skills      Individual skills by exact name")
    print("  [ ] 4. search      Search skills by keyword (e.g. seo, crm, pricing)")
    print(f"  [ ] 5. all         Complete catalog ({total} skills)")
    mode = input("\nMode [1]: ").strip().lower() or "1"
    if mode in ("5", "all"):
        return all_skills(catalog)
    if mode in ("1", "role", "roles", "bundles", "bundle"):
        details = {
            name: f"({len(BUNDLES[name])} skills) — {BUNDLE_META[name].get('label', name)}"
            for name in BUNDLES
        }
        names = checkbox_menu("Choose role / bundle", list(BUNDLES.keys()), details)
        return dedupe(resolve_skill_names([skill for name in names for skill in BUNDLES[name]], catalog))
    if mode in ("2", "categories", "category"):
        details = {name: f"({len(catalog[name])} skills)" for name in catalog}
        names = checkbox_menu("Choose categories", sorted(catalog), details)
        return [skill for name in names for skill in catalog[name]]
    if mode in ("3", "skills", "skill"):
        names = input("Exact skill names, comma-separated: ").strip().split(",")
        return resolve_skill_names([name.strip() for name in names if name.strip()], catalog)
    if mode in ("4", "search"):
        query = input("Search keyword: ").strip()
        if not query:
            raise SystemExit("Empty search query.")
        matches = search_catalog(query, catalog)
        if not matches:
            raise SystemExit(f"No skills matched: {query}")
        labels = [f"{p.parent.name}/{p.name}" for p, _ in matches]
        details = {f"{p.parent.name}/{p.name}": (d[:72] + "..." if len(d) > 75 else d) for p, d in matches}
        chosen = checkbox_menu(f"Search results for '{query}'", labels, details)
        return resolve_skill_names([item.split("/")[-1] for item in chosen], catalog)
    raise SystemExit(f"Unknown mode: {mode}")


def resolve_requested_targets(values: list[str] | None) -> list[Target]:
    values = parse_csv(values)
    if not values:
        return []
    if "all" in values:
        return list(TARGETS)
    selected: list[Target] = []
    for value in values:
        target = next((item for item in TARGETS if value in (item.key, *item.aliases)), None)
        if not target:
            raise SystemExit(f"Unknown target: {value}")
        if target not in selected:
            selected.append(target)
    return selected


def resolve_requested_skills(args: argparse.Namespace, catalog: dict[str, list[Path]]) -> list[Path]:
    requested = any((args.all, args.bundle, args.category, args.skill))
    if not requested:
        return []
    selected: list[Path] = []
    if args.all:
        selected.extend(all_skills(catalog))
    raw_bundles = parse_csv(args.bundle)
    bundles: list[str] = []
    unknown_bundles: list[str] = []
    for name in raw_bundles:
        canonical = BUNDLE_ALIASES.get(name)
        if canonical:
            bundles.append(canonical)
        else:
            unknown_bundles.append(name)
    if unknown_bundles:
        raise SystemExit("Unknown bundle(s): " + ", ".join(sorted(set(unknown_bundles))))
    selected.extend(resolve_skill_names([skill for name in bundles for skill in BUNDLES[name]], catalog))
    categories = parse_csv(args.category)
    unknown_categories = sorted(set(categories) - set(catalog))
    if unknown_categories:
        raise SystemExit("Unknown category(s): " + ", ".join(unknown_categories))
    selected.extend(skill for name in categories for skill in catalog[name])
    selected.extend(resolve_skill_names(parse_csv(args.skill), catalog))
    selected = dedupe(selected)
    excluded = set(parse_csv(args.exclude))
    lookup = {path.name: path for path in all_skills(catalog)}
    unknown_excluded = sorted(excluded - set(lookup))
    if unknown_excluded:
        raise SystemExit("Unknown exclude skill(s): " + ", ".join(unknown_excluded))
    return [path for path in selected if path.name not in excluded]


def load_config(path: str) -> dict:
    config_path = Path(path).expanduser()
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Config file not found: {config_path}")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {config_path}: {exc}")
    if not isinstance(data, dict):
        raise SystemExit(f"Config root must be a JSON object: {config_path}")
    allowed = {"targets", "scope", "project", "dir", "bundles", "categories", "skills", "exclude", "all", "force", "no_gh"}
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise SystemExit(f"Unknown config key(s) in {config_path}: {', '.join(unknown)}")
    return data


def apply_config(args: argparse.Namespace, config: dict) -> None:
    """Fill unset CLI options from a JSON config dict (CLI flags win)."""
    def as_list(value) -> list[str] | None:
        if value is None:
            return None
        if isinstance(value, str):
            return [value]
        return [str(item) for item in value]

    if args.target is None and config.get("targets") is not None:
        args.target = as_list(config["targets"])
    if args.scope is None and config.get("scope") is not None:
        if config["scope"] not in ("project", "user"):
            raise SystemExit(f"Invalid config scope: {config['scope']!r}")
        args.scope = config["scope"]
    if args.project == os.getcwd() and config.get("project"):
        args.project = str(config["project"])
    if args.dir is None and config.get("dir"):
        args.dir = str(config["dir"])
    if args.bundle is None and config.get("bundles") is not None:
        args.bundle = as_list(config["bundles"])
    if args.category is None and config.get("categories") is not None:
        args.category = as_list(config["categories"])
    if args.skill is None and config.get("skills") is not None:
        args.skill = as_list(config["skills"])
    if args.exclude is None and config.get("exclude") is not None:
        args.exclude = as_list(config["exclude"])
    if not args.all and config.get("all"):
        args.all = True
    if not args.force and config.get("force"):
        args.force = True
    if not args.no_gh and config.get("no_gh"):
        args.no_gh = True


def resolved_config_dict(args: argparse.Namespace) -> dict:
    return {
        "targets": args.target if args.target is not None else ["claude"],
        "scope": args.scope or "project",
        "project": args.project,
        "dir": args.dir,
        "bundles": parse_csv(args.bundle) if (args.bundle or args.all or args.category or args.skill) else ["startup-essentials"],
        "categories": parse_csv(args.category),
        "skills": parse_csv(args.skill),
        "exclude": parse_csv(args.exclude),
        "all": bool(args.all),
        "force": bool(args.force),
        "no_gh": bool(args.no_gh),
    }


def destination_root(target: Target, project: Path, scope: str, custom_dir: Path | None = None) -> Path:
    if custom_dir is not None:
        return custom_dir
    template = target.project_path if scope == "project" else target.user_path
    base = Path(template).expanduser()
    return base if base.is_absolute() else project / base


def plan_payload(targets: list[Target], selected: list[Path], project: Path, scope: str, force: bool, custom_dir: Path | None, no_gh: bool) -> dict:
    return {
        "mode": "install",
        "dry_run": True,
        "scope": scope,
        "project": str(project),
        "dir": str(custom_dir) if custom_dir else None,
        "force": force,
        "no_gh": no_gh,
        "gh_skill_available": has_gh_skill(),
        "skill_count": len(selected),
        "skills": [path.name for path in selected],
        "targets": [
            {
                "key": target.key,
                "gh_agent": target.gh_agent,
                "destination": str(destination_root(target, project, scope, custom_dir)),
                "existing": sum((destination_root(target, project, scope, custom_dir) / s.name).exists() for s in selected),
            }
            for target in targets
        ],
    }


def print_plan(targets: list[Target], selected: list[Path], project: Path, scope: str, force: bool, custom_dir: Path | None = None) -> None:
    print("\nInstallation plan")
    print(f"  Selection: {len(selected)} skills across {len({path.parent.name for path in selected})} categories")
    print(f"  Scope: {scope}" + (f" (custom --dir {custom_dir})" if custom_dir else ""))
    print(f"  Existing folders: {'replace (--force)' if force else 'skip (safe default)'}")
    for target in targets:
        destination = destination_root(target, project, scope, custom_dir)
        collisions = sum((destination / skill.name).exists() for skill in selected)
        print(f"  [ ] {target.label}: {destination} ({collisions} existing)")


def run(command: list[str], *, cwd: Path, dry_run: bool) -> int:
    print("$ " + " ".join(command))
    return 0 if dry_run else subprocess.run(command, cwd=cwd, check=False).returncode


def referenced_shared_files(source_skill: Path) -> set[str]:
    referenced: set[str] = set()
    for markdown in source_skill.rglob("*.md"):
        referenced.update(re.findall(r"(?<![A-Za-z0-9_./-])references/([A-Za-z0-9._-]+\.md)", markdown.read_text(encoding="utf-8", errors="replace")))
    return referenced


def copy_shared_references(destination: Path, sources: list[Path], dry_run: bool) -> int:
    copied = 0
    for source_skill in sources:
        for filename in sorted(referenced_shared_files(source_skill)):
            source = SHARED_REFERENCES / filename
            local_source = source_skill / "references" / filename
            if not source.exists() or local_source.exists():
                continue
            target = destination / source_skill.name / "references" / filename
            if not dry_run:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            copied += 1
    if copied:
        print(f"  materialize {copied} shared reference file(s)")
    return copied


def restore_script_permissions(destination: Path, installed: list[Path], dry_run: bool) -> None:
    if dry_run:
        return
    for source_skill in installed:
        src_scripts = source_skill / "scripts"
        dst_scripts = destination / source_skill.name / "scripts"
        if not src_scripts.is_dir() or not dst_scripts.is_dir():
            continue
        for src_file in src_scripts.rglob("*"):
            if not src_file.is_file():
                continue
            if src_file.stat().st_mode & 0o111:
                dst_file = dst_scripts / src_file.relative_to(src_scripts)
                if dst_file.is_file():
                    dst_file.chmod(dst_file.stat().st_mode | 0o755)


def copy_skills(destination: Path, selected: list[Path], dry_run: bool, force: bool) -> tuple[int, int, int]:
    if dry_run and len(selected) > 20:
        print(f"  COPY {len(selected)} selected skill folders -> {destination}")
        copy_shared_references(destination, selected, dry_run=True)
        return len(selected), 0, 0
    installed = skipped = failed = 0
    installed_sources: list[Path] = []
    for source in selected:
        target_dir = destination / source.name
        if target_dir.exists() and not force:
            print(f"  SKIP {source.name}: already exists")
            skipped += 1
            continue
        if dry_run:
            print(f"  COPY {source.parent.name}/{source.name} -> {target_dir}")
        else:
            destination.mkdir(parents=True, exist_ok=True)
            if target_dir.exists():
                shutil.rmtree(target_dir)
            shutil.copytree(source, target_dir, ignore=shutil.ignore_patterns(".DS_Store", "*.pyc", "__pycache__"))
        installed += 1
        installed_sources.append(source)
    copy_shared_references(destination, installed_sources, dry_run)
    return installed, skipped, failed


def install_target(target: Target, selected: list[Path], project: Path, scope: str, dry_run: bool, force: bool, custom_dir: Path | None = None, no_gh: bool = False) -> tuple[int, int, int]:
    destination = destination_root(target, project, scope, custom_dir)
    missing = [skill for skill in selected if force or not (destination / skill.name).exists()]
    skipped = len(selected) - len(missing)
    for skill in selected:
        if skill not in missing:
            print(f"  SKIP {skill.name}: already exists")
    if not missing:
        return 0, skipped, 0

    if not no_gh and target.gh_agent and has_gh_skill():
        installed: list[Path] = []
        failed = 0
        use_all = custom_dir is None and len(missing) == len(all_skills(discover_catalog())) and skipped == 0
        scope_flags = ["--dir", str(destination)] if custom_dir else ["--agent", target.gh_agent, "--scope", scope]
        commands = [(None, ["gh", "skill", "install", str(ROOT), "--from-local", "--all", *scope_flags])] if use_all else [
            (skill, ["gh", "skill", "install", str(ROOT), f"{skill.parent.name}/{skill.name}", "--from-local", *scope_flags]) for skill in missing
        ]
        for skill, command in commands:
            if force:
                command.append("--force")
            code = run(command, cwd=project, dry_run=dry_run)
            if code == 0:
                installed.extend(missing if skill is None else [skill])
            else:
                failed += len(missing) if skill is None else 1
        copy_shared_references(destination, installed, dry_run)
        restore_script_permissions(destination, installed, dry_run)
        return len(installed), skipped, failed

    print("  Using built-in local copy path (--no-gh or gh skill unavailable).")
    installed, copy_skipped, failed = copy_skills(destination, missing, dry_run, force)
    return installed, skipped + copy_skipped, failed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Install GTM skills interactively, via CLI flags, or from a gtm-skills.json config.")
    parser.add_argument("--target", action="append", help="Target agent key or alias (repeatable or comma-separated; 'all' for all targets).")
    parser.add_argument("--scope", choices=("project", "user"), help="Install scope (default: project).")
    parser.add_argument("--project", default=os.getcwd(), help="Project directory for project-scoped installs (default: cwd).")
    parser.add_argument("--dir", dest="dir", help="Install into this exact custom directory for every selected target.")
    parser.add_argument("--bundle", "--role", dest="bundle", action="append", help="Curated bundle or role library; repeatable or comma-separated.")
    parser.add_argument("--category", action="append", help="Category; repeatable or comma-separated.")
    parser.add_argument("--skill", action="append", help="Exact skill name; repeatable or comma-separated.")
    parser.add_argument("--exclude", action="append", help="Skill name(s) to exclude from the selection; repeatable or comma-separated.")
    parser.add_argument("--all", action="store_true", default=None, help="Install every skill in the current catalog.")
    parser.add_argument("--force", action="store_true", default=None, help="Explicitly replace existing skill folders.")
    parser.add_argument("--no-gh", action="store_true", default=None, help="Force dependency-free local copy mode (skip gh skill).")
    parser.add_argument("--config", help="Path to declarative JSON config (gtm-skills.json).")
    parser.add_argument("--init-config", "--print-config", dest="init_config", action="store_true", help="Print resolved starter JSON config to stdout and exit.")
    parser.add_argument("--yes", action="store_true", help="Apply a non-interactive plan without confirmation.")
    parser.add_argument("--dry-run", action="store_true", help="Print the exact plan without changing files.")
    parser.add_argument("--list-bundles", action="store_true", help="List curated bundle names and exact contents.")
    parser.add_argument("--list-targets", action="store_true", help="List supported installer targets, aliases, and discovery paths.")
    parser.add_argument("--list-categories", action="store_true", help="List catalog categories and skill counts.")
    parser.add_argument("--list-skills", action="store_true", help="List all skill names with category/slug.")
    parser.add_argument("--search", metavar="KEYWORD", help="Search catalog skills by keyword across slug, category, and description.")
    parser.add_argument("--json", action="store_true", help="Print the installation plan as JSON and exit without changes.")
    parser.add_argument("--status", action="store_true", help="Inspect which catalog skills are already installed in the selected targets.")
    parser.add_argument("--uninstall", action="store_true", help="Remove the selected skills from the selected target directories (with confirmation).")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    catalog = discover_catalog()
    if not catalog:
        raise SystemExit(f"No skills found under {SKILLS}")

    if args.config:
        apply_config(args, load_config(args.config))
    if args.scope is None:
        args.scope = None  # keep None sentinel for interactive scope prompt below
    args.force = bool(args.force)
    args.all = bool(args.all)
    args.no_gh = bool(args.no_gh)

    if args.init_config:
        print(json.dumps(resolved_config_dict(args), indent=2))
        return 0

    if args.list_bundles:
        for name in BUNDLES:
            meta = BUNDLE_META[name]
            print(f"{name} ({len(BUNDLES[name])}) — {meta.get('label', name)}: {', '.join(BUNDLES[name])}")
        return 0
    if args.search:
        matches = search_catalog(args.search, catalog)
        if not matches:
            print(f"No skills matched '{args.search}'.")
            return 0
        print(f"Matches for '{args.search}' ({len(matches)}):")
        for path, desc in matches:
            short = desc[:90] + "..." if len(desc) > 93 else desc
            print(f"  {path.parent.name}/{path.name} — {short}")
        return 0
    if args.list_targets:
        for t in TARGETS:
            alias_text = f" (aliases: {', '.join(t.aliases)})" if t.aliases else ""
            print(f"{t.key}{alias_text}\n  gh_agent={t.gh_agent}  project={t.project_path}  user={t.user_path}  — {t.notes}")
        return 0
    if args.list_categories:
        for name in sorted(catalog):
            print(f"{name} ({len(catalog[name])})")
        return 0
    if args.list_skills:
        for name in sorted(catalog):
            for path in catalog[name]:
                print(f"{name}/{path.name}")
        return 0

    custom_dir = Path(args.dir).expanduser().resolve() if args.dir else None
    project = Path(args.project).expanduser().resolve()
    has_selection_flags = bool(args.all or args.bundle or args.category or args.skill)
    interactive = not args.target and not has_selection_flags and not args.config and not (args.status or args.uninstall)

    scope = choose_scope() if interactive and args.scope is None else args.scope or "project"

    if args.status:
        status_targets = resolve_requested_targets(args.target) or list(TARGETS)
        rows = []
        for t in status_targets:
            dest = destination_root(t, project, scope, custom_dir)
            installed_names = sorted(s.name for s in all_skills(catalog) if (dest / s.name / "SKILL.md").is_file())
            rows.append({"target": t.key, "destination": str(dest), "installed_count": len(installed_names), "skills": installed_names})
        if args.json:
            print(json.dumps(rows, indent=2))
            return 0
        print(f"Installed GTM skills (scope={scope}):")
        for row in rows:
            print(f"  {row['target']}: {row['destination']} — {row['installed_count']} skills installed")
        return 0

    targets = choose_targets() if interactive else resolve_requested_targets(args.target) or [TARGETS[0]]
    selected = choose_skills(catalog) if interactive else resolve_requested_skills(args, catalog)
    if not selected and not args.uninstall:
        selected = all_skills(catalog)
    if not selected:
        raise SystemExit("No skills selected. Pass --skill, --bundle, --category, or --all (check --exclude values).")

    if args.json:
        payload = plan_payload(targets, selected, project, scope, args.force, custom_dir, args.no_gh)
        print(json.dumps(payload, indent=2))
        return 0

    if args.uninstall:
        removed = 0
        for target in targets:
            dest = destination_root(target, project, scope, custom_dir)
            present = [s.name for s in selected if (dest / s.name).is_dir()]
            print(f"\nUninstall preview — {target.label} ({dest}): {len(present)} skill folder(s)")
            for name in present:
                print(f"  REMOVE {dest / name}")
            if args.dry_run or not present:
                continue
            if not args.yes:
                answer = input("Remove these skill folders? [y/N]: ").strip().lower()
                if answer not in ("y", "yes"):
                    print("Skipped (not confirmed).")
                    continue
            for name in present:
                victim = dest / name
                # Safety: only remove direct children of the resolved destination root.
                if victim.resolve().parent != dest.resolve():
                    raise SystemExit(f"Refusing unsafe path: {victim}")
                shutil.rmtree(victim)
                removed += 1
        print(f"\nUninstall complete: removed={removed} skill folder(s).")
        return 0

    print_plan(targets, selected, project, scope, args.force, custom_dir)
    if not args.dry_run and not args.yes:
        answer = input("\nApply this plan? [y/N]: ").strip().lower()
        if answer not in ("y", "yes"):
            print("Cancelled. Nothing changed.")
            return 0
    if scope == "project" and not args.dry_run:
        project.mkdir(parents=True, exist_ok=True)

    installed = skipped = failed = 0
    for target in targets:
        print(f"\n==> {target.label}")
        result = install_target(target, selected, project, scope, args.dry_run, args.force, custom_dir, args.no_gh)
        installed += result[0]
        skipped += result[1]
        failed += result[2]

    print(f"\nDone: selected={len(selected)}, targets={len(targets)}, installed={installed}, skipped={skipped}, failed={failed}, catalog={len(all_skills(catalog))}.")
    if args.dry_run:
        print("Dry run only; nothing changed.")
    elif any(target.key == "claude" for target in targets):
        print("Claude Code discovers project skills in .claude/skills and user skills in ~/.claude/skills.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
