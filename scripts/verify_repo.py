#!/usr/bin/env python3
"""Phantom repository verification.

Read-only structural + safety gate for the Phantom scaffold. Enforces that the
repo's shape and the secret-firewall invariant hold before any future work lands.
This script changes nothing; it only inspects files and exits non-zero on failure.

Run from the repo root:  python3 scripts/verify_repo.py
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Required files that must exist for the scaffold to be intact.
REQUIRED_PATHS = [
    "docs/PHANTOM_CONTROL_RUNTIME.md",
    "docs/phantom_windows11_optimization_runbook.md",
    "docs/SAFETY_MODEL.md",
    "prompts/PHANTOM_PROMPT_STACK.md",
    "prompts/PHANTOM_ENGINEERING_PROMPTS.md",
    "prompts/PHANTOM_TECH_STACK_PROMPTS.md",
    "agents/phantom_audit_agent.ps1",
    "tests/zero-change-proof.md",
    "platform/future-control-plane.md",
    # Phase 0.2 — release / trust hardening docs.
    "SECURITY.md",
    "CHANGELOG.md",
    "docs/RELEASE_PROCESS.md",
    "docs/PUBLIC_RUN_GUIDE.md",
    "docs/SUPPLY_CHAIN.md",
    "docs/BRANCH_PROTECTION.md",
]

# Major paths the README must reference so the docs stay discoverable.
README_REQUIRED_LINKS = [
    "docs/PHANTOM_CONTROL_RUNTIME.md",
    "docs/phantom_windows11_optimization_runbook.md",
    "docs/SAFETY_MODEL.md",
    "prompts/PHANTOM_PROMPT_STACK.md",
    "prompts/PHANTOM_ENGINEERING_PROMPTS.md",
    "prompts/PHANTOM_TECH_STACK_PROMPTS.md",
    "agents/phantom_audit_agent.ps1",
    # Phase 0.2 — trust docs must stay linked from the README.
    "SECURITY.md",
    "CHANGELOG.md",
    "docs/RELEASE_PROCESS.md",
    "docs/PUBLIC_RUN_GUIDE.md",
    "docs/SUPPLY_CHAIN.md",
    "docs/BRANCH_PROTECTION.md",
]

# Secret-field name tokens (PHANTOM-CORE secret firewall). These must never appear
# as a schema property name, nor as a labelled value in an example. They are allowed
# in prose/descriptions where they appear as prohibition text, so the schema check
# inspects property KEYS only, and the example check looks for "label: value" shapes.
FORBIDDEN_FIELD_TOKENS = [
    r"bitlocker",
    r"recovery[\s_-]*key",
    r"windows[\s_-]*password",
    r"saved[\s_-]*password",
    r"browser[\s_-]*password",
    r"password[\s_-]*vault",
    r"2fa[\s_-]*seed",
    r"private[\s_-]*key",
    r"banking",
]
FORBIDDEN_FIELD_RE = re.compile("|".join(FORBIDDEN_FIELD_TOKENS), re.IGNORECASE)

# A labelled secret value in an example, e.g. "password: hunter2" or "recovery key = 123".
# Values that are clearly placeholders / prohibition text are not flagged.
SAFE_VALUE_RE = re.compile(
    r"^(?:redacted|none|never|forbidden|n/?a|<[^>]*>|\(.*\)|hidden|\*+)\b",
    re.IGNORECASE,
)
LABELLED_SECRET_RE = re.compile(
    r"(?P<label>" + "|".join(FORBIDDEN_FIELD_TOKENS) + r")\s*[:=]\s*(?P<value>\S.*)$",
    re.IGNORECASE,
)
# Shapes that look like an actual leaked secret regardless of label.
SECRET_SHAPE_RES = [
    re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    re.compile(r"\b\d{6}-\d{6}-\d{6}-\d{6}-\d{6}-\d{6}-\d{6}-\d{6}\b"),  # BitLocker key shape
]


class Reporter:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def ok(self, msg: str) -> None:
        print(f"  PASS  {msg}")

    def fail(self, msg: str) -> None:
        print(f"  FAIL  {msg}")
        self.failures.append(msg)

    def skip(self, msg: str) -> None:
        print(f"  SKIP  {msg}")


def check_schemas_parse(r: Reporter) -> None:
    print("[1] Parse schemas/*.json")
    schema_files = sorted((REPO_ROOT / "schemas").glob("*.json"))
    if not schema_files:
        r.fail("no schema files found under schemas/")
        return
    for f in schema_files:
        try:
            json.loads(f.read_text(encoding="utf-8"))
            r.ok(f"{f.relative_to(REPO_ROOT)} parses")
        except json.JSONDecodeError as e:
            r.fail(f"{f.relative_to(REPO_ROOT)} invalid JSON: {e}")


def check_required_paths(r: Reporter) -> None:
    print("[2] Required paths exist")
    for rel in REQUIRED_PATHS:
        if (REPO_ROOT / rel).is_file():
            r.ok(rel)
        else:
            r.fail(f"missing required path: {rel}")


def check_no_nested_phantom(r: Reporter) -> None:
    print("[3] No nested phantom/ directory")
    nested = REPO_ROOT / "phantom"
    if nested.exists():
        r.fail("nested 'phantom/' directory exists at repo root (tree must be flat)")
    else:
        r.ok("no nested phantom/ directory")


def _iter_property_names(node) -> "list[str]":
    """Yield every key declared under a JSON Schema 'properties' object."""
    names: list[str] = []
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "properties" and isinstance(value, dict):
                names.extend(value.keys())
            names.extend(_iter_property_names(value))
    elif isinstance(node, list):
        for item in node:
            names.extend(_iter_property_names(item))
    return names


def check_schema_property_names(r: Reporter) -> None:
    print("[4a] No forbidden secret-field names in schema properties")
    clean = True
    for f in sorted((REPO_ROOT / "schemas").glob("*.json")):
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue  # already reported in [1]
        for name in _iter_property_names(doc):
            if FORBIDDEN_FIELD_RE.search(name):
                r.fail(f"{f.relative_to(REPO_ROOT)}: forbidden property name '{name}'")
                clean = False
    if clean:
        r.ok("no forbidden property names in any schema")


def check_example_values(r: Reporter) -> None:
    print("[4b] No forbidden secret values in examples/")
    clean = True
    for f in sorted((REPO_ROOT / "examples").glob("*")):
        if not f.is_file():
            continue
        for lineno, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for shape in SECRET_SHAPE_RES:
                if shape.search(line):
                    r.fail(f"{f.relative_to(REPO_ROOT)}:{lineno}: secret-shaped value")
                    clean = False
            m = LABELLED_SECRET_RE.search(line)
            if m and not SAFE_VALUE_RE.match(m.group("value").strip()):
                r.fail(
                    f"{f.relative_to(REPO_ROOT)}:{lineno}: labelled secret value "
                    f"'{m.group('label')}'"
                )
                clean = False
    if clean:
        r.ok("no forbidden secret values in examples/")


def check_powershell_parse(r: Reporter) -> None:
    print("[5] PowerShell parse of audit agent (best-effort)")
    agent = REPO_ROOT / "agents" / "phantom_audit_agent.ps1"
    pwsh = shutil.which("pwsh")
    if not pwsh:
        r.skip("pwsh not available on this runner; skipping (not a failure)")
        return
    script = (
        "$tokens=$null; $errs=$null; "
        "[System.Management.Automation.Language.Parser]::ParseFile("
        f"'{agent.as_posix()}',[ref]$tokens,[ref]$errs) | Out-Null; "
        "if ($errs -and $errs.Count -gt 0) { "
        "$errs | ForEach-Object { Write-Error $_.Message }; exit 2 } exit 0"
    )
    proc = subprocess.run(
        [pwsh, "-NoProfile", "-NonInteractive", "-Command", script],
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        r.ok("phantom_audit_agent.ps1 parses with no syntax errors")
    else:
        r.fail(f"PowerShell parse errors:\n{proc.stderr.strip()}")


def check_readme_links(r: Reporter) -> None:
    print("[6] README references major paths")
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for rel in README_REQUIRED_LINKS:
        if rel in readme:
            r.ok(f"README references {rel}")
        else:
            r.fail(f"README does not reference {rel}")


def main() -> int:
    print("Phantom repository verification (read-only)\n")
    r = Reporter()
    check_schemas_parse(r)
    check_required_paths(r)
    check_no_nested_phantom(r)
    check_schema_property_names(r)
    check_example_values(r)
    check_powershell_parse(r)
    check_readme_links(r)

    print()
    if r.failures:
        print(f"VERIFICATION FAILED — {len(r.failures)} problem(s):")
        for f in r.failures:
            print(f"  - {f}")
        return 1
    print("VERIFICATION PASSED — all invariants hold.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
