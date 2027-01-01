#!/usr/bin/env python3
"""Audit executable domain scripts under skills/*/*/scripts/ (excluding check-output.py)."""

from __future__ import annotations

import ast
import py_compile
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
TIMEOUT_SECONDS = 5

BLOCKED_MODULES = {
    "requests",
    "urllib",
    "http",
    "socket",
    "ftplib",
    "smtplib",
    "ssl",
    "openpyxl",
    "pandas",
    "dotenv",
    "httpx",
    "aiohttp",
    "boto3",
}

ALLOWED_STDLIB = set(sys.stdlib_module_names) | {"__future__"}


def is_sibling_module(module_name: str, scripts_dir: Path) -> bool:
    top = module_name.split(".")[0]
    return (scripts_dir / f"{top}.py").is_file() or (scripts_dir / top / "__init__.py").is_file()


def check_ast_imports(tree: ast.AST, scripts_dir: Path, rel: Path) -> list[str]:
    errors: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                top = name.split(".")[0]
                if name == "urllib.parse" or name.startswith("urllib.parse."):
                    continue
                if top in BLOCKED_MODULES:
                    errors.append(f"{rel}:{node.lineno}: forbidden import '{name}'")
                    continue
                if top not in ALLOWED_STDLIB and not is_sibling_module(name, scripts_dir):
                    errors.append(f"{rel}:{node.lineno}: non-stdlib import '{name}'")
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if node.level > 0:
                if mod and not is_sibling_module(mod, scripts_dir):
                    errors.append(f"{rel}:{node.lineno}: unresolved relative import '.{mod}'")
                continue
            if not mod:
                continue
            top = mod.split(".")[0]
            if mod == "urllib.parse" or mod.startswith("urllib.parse."):
                continue
            if mod == "urllib" and all(alias.name == "parse" for alias in node.names):
                continue
            if top in BLOCKED_MODULES:
                imported = ", ".join(alias.name for alias in node.names)
                errors.append(f"{rel}:{node.lineno}: forbidden import 'from {mod} import {imported}'")
                continue
            if top not in ALLOWED_STDLIB and not is_sibling_module(mod, scripts_dir):
                errors.append(f"{rel}:{node.lineno}: non-stdlib import 'from {mod} import ...'")

    return errors


def has_traceback(proc: subprocess.CompletedProcess[str]) -> bool:
    combined = f"{proc.stdout}\n{proc.stderr}"
    return "Traceback (most recent call last):" in combined


def discover_domain_scripts() -> list[Path]:
    scripts: list[Path] = []
    for scripts_dir in sorted(SKILLS_DIR.glob("*/*/scripts")):
        if not scripts_dir.is_dir():
            continue
        for path in sorted(scripts_dir.rglob("*.py")):
            if "fixtures" in path.relative_to(scripts_dir).parts:
                continue
            if path.name == "check-output.py":
                continue
            scripts.append(path)
    return scripts


def main() -> int:
    scripts = discover_domain_scripts()
    failures: list[str] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_root = Path(tmpdir)
        nonexistent_input = tmp_root / "does-not-exist-input.json"

        for idx, script in enumerate(scripts):
            rel = script.relative_to(ROOT)
            skill_dir = script.parents[1]
            scripts_dir = script.parent

            # 1. Executable bit check (0o111)
            if not (script.stat().st_mode & 0o111):
                failures.append(f"{rel}: is not executable (missing +x / 0o111)")

            # 2. Byte-compile check (writes .pyc to tmpdir, never into skills/)
            tmp_pyc = tmp_root / f"mod_{idx}.pyc"
            try:
                py_compile.compile(str(script), cfile=str(tmp_pyc), doraise=True)
            except py_compile.PyCompileError as exc:
                failures.append(f"{rel}: py_compile failed: {exc}")
                continue

            # 3. AST import inspection
            try:
                source = script.read_text(encoding="utf-8")
                tree = ast.parse(source, filename=str(rel))
            except SyntaxError as exc:
                failures.append(f"{rel}: syntax error: {exc}")
                continue
            failures.extend(check_ast_imports(tree, scripts_dir, rel))

            # 4. Runtime smoke tests
            try:
                help_proc = subprocess.run(
                    [sys.executable, str(script), "--help"],
                    cwd=skill_dir,
                    stdin=subprocess.DEVNULL,
                    capture_output=True,
                    text=True,
                    timeout=TIMEOUT_SECONDS,
                    check=False,
                )
                if help_proc.returncode != 0 or has_traceback(help_proc):
                    failures.append(
                        f"{rel}: --help exited {help_proc.returncode} (expected 0, no traceback)"
                    )

                no_args_proc = subprocess.run(
                    [sys.executable, str(script)],
                    cwd=skill_dir,
                    stdin=subprocess.DEVNULL,
                    capture_output=True,
                    text=True,
                    timeout=TIMEOUT_SECONDS,
                    check=False,
                )
                if no_args_proc.returncode != 2 or has_traceback(no_args_proc):
                    failures.append(
                        f"{rel}: no-argument run exited {no_args_proc.returncode} "
                        "(expected 2, no traceback)"
                    )

                missing_proc = subprocess.run(
                    [sys.executable, str(script), str(nonexistent_input)],
                    cwd=skill_dir,
                    stdin=subprocess.DEVNULL,
                    capture_output=True,
                    text=True,
                    timeout=TIMEOUT_SECONDS,
                    check=False,
                )
                if missing_proc.returncode != 2 or has_traceback(missing_proc):
                    failures.append(
                        f"{rel}: nonexistent input exited {missing_proc.returncode} "
                        "(expected 2, no traceback)"
                    )
            except subprocess.TimeoutExpired:
                failures.append(f"{rel}: exceeded {TIMEOUT_SECONDS}s timeout during smoke test")

    if failures:
        print(f"Domain script audit failed: {len(failures)} issue(s) across {len(scripts)} script(s)")
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print(
        f"Domain script audit passed: {len(scripts)} domain script(s) verified "
        "(py_compile, +x, offline stdlib AST, --help -> 0, missing/no-args -> 2)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
