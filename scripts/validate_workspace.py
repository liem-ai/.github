#!/usr/bin/env python3
"""Validate a local LIEM AI workspace. Read-only and offline.

Checks the repository registry and every registry repository found in the
workspace directory. Nothing is modified and no network request is made.
Standard library only; YAML files are parsed only if PyYAML happens to be
installed, otherwise that check is reported as skipped.

Two registries exist. The public one, in this repository, lists public
repositories only. The detailed one is private and is used when its
repository is checked out in the workspace, or when --registry names it.
Without it, only the public repositories are checked.

Exit codes: 0 no errors, 1 errors found (or warnings with --strict),
2 the validator could not run.

Usage:
    python scripts/validate_workspace.py --workspace /path/to/LIEM-AI [--registry FILE]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

PUBLIC_REGISTRY_PATH = Path(__file__).resolve().parent.parent / "registry" / "repositories.json"
DETAILED_REGISTRY = ("liem-architecture", "registry", "repositories.json")
PUBLIC_FIELDS = ("name", "description", "kind", "recommended_visibility", "status")

MAX_FILE_BYTES = 5 * 1024 * 1024
MAX_TEXT_SCAN_BYTES = 1024 * 1024
SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache",
    ".next",
}  # fmt: skip
DATA_OR_MODEL_SUFFIXES = {
    ".safetensors", ".ckpt", ".pt", ".pth", ".bin", ".onnx", ".gguf", ".h5", ".hdf5",
    ".parquet", ".arrow", ".npy", ".npz", ".pkl", ".pickle", ".tar", ".tgz", ".zip", ".7z",
    ".step", ".stp", ".iges", ".igs", ".sldprt", ".sldasm", ".dwg",
}  # fmt: skip
TEXT_SUFFIXES = {
    ".md", ".py", ".toml", ".yml", ".yaml", ".json", ".txt", ".cfg", ".ini", ".csv",
    ".ts", ".tsx", ".js", ".mjs", ".sh", ".example", "",
}  # fmt: skip
CONFIG_SUFFIXES = {".toml", ".yml", ".yaml", ".json", ".ini", ".cfg", ".example"}

REQUIRED_FIELDS = (
    "name", "description", "division", "kind", "business_purpose", "technical_responsibilities",
    "boundaries", "dependencies", "recommended_visibility", "priority", "status", "phase",
    "deliverables", "discipline", "license_decision", "initial_workspace",
)  # fmt: skip
ALLOWED = {
    "kind": {"config", "docs", "python", "platform"},
    "recommended_visibility": {"public", "private"},
    "priority": {"P0", "P1", "P2", "P3"},
    "status": {"active", "scaffolded", "planned"},
}

COMMON_FILES = ("README.md", "AGENTS.md", "CLAUDE.md", ".gitignore", ".editorconfig")
CODE_FILES = ("CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", ".env.example")
PYTHON_FILES = (
    "pyproject.toml", "docs/PRD.md", "docs/ARCHITECTURE.md", "docs/ROADMAP.md", "docs/API_SPECIFICATION.md",
)  # fmt: skip
REQUIRED_BY_NAME = {
    ".github": (
        "profile/README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "SUPPORT.md",
        "GOVERNANCE.md", "PULL_REQUEST_TEMPLATE.md", "ISSUE_TEMPLATE/config.yml",
        "ISSUE_TEMPLATE/bug_report.yml", "ISSUE_TEMPLATE/feature_request.yml",
        "ISSUE_TEMPLATE/research_proposal.yml", "ISSUE_TEMPLATE/model_evaluation.yml",
        "workflow-templates/python-ci.yml", "workflow-templates/python-ci.properties.json",
        "workflow-templates/documentation-ci.yml", "workflow-templates/documentation-ci.properties.json",
        "workflow-templates/typescript-ci.yml", "workflow-templates/typescript-ci.properties.json",
        "workflow-templates/schema-validation.yml", "workflow-templates/schema-validation.properties.json",
        "docs/ORGANIZATION_SETUP.md", "docs/DEVELOPMENT_STANDARDS.md", "docs/REPOSITORY_REGISTRY.md",
        "docs/REPOSITORY_BOOTSTRAP.md", "docs/GITHUB_PROJECT_SETUP.md", "docs/ACCESS_CONTROL.md",
        "docs/PHASE_0_CHECKLIST.md", "docs/BRAND_GUIDELINES.md", "profile/assets/liem-logo.png",
        "scripts/bootstrap_workspace.py", "scripts/validate_workspace.py",
        "registry/repositories.json",
    ),
}  # fmt: skip

# Basic, non-invasive credential patterns. Matches are reported by location
# and pattern name only; the matched text is never printed.
CREDENTIAL_PATTERNS = {
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "AWS access key id": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "GitHub fine-grained token": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    "API key with sk- prefix": re.compile(r"\bsk-[A-Za-z0-9_\-]{32,}\b"),
    "Slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}\b"),
}
ASSIGNED_SECRET = re.compile(
    r"(?i)\b[\w.-]*(api[_-]?key|secret|token|passwd|password)[\w.-]*\s*[:=]\s*['\"][A-Za-z0-9/+_\-]{20,}['\"]"
)
PLACEHOLDER = re.compile(r"(?i)\b(changeme|change_me|replace_me|replaceme|your[-_]\w+[-_]here|xxx+)\b")
SENSITIVE_NAME = re.compile(r"(?i)(key|secret|token|password|passwd|credential)")
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_REF = re.compile(r"""<(?:img|a|source)\b[^>]*?\b(?:src|href|srcset)\s*=\s*["']([^"'\s]+)["']""", re.I)
MD_FENCE = re.compile(r"```.*?```", re.DOTALL)
MD_INLINE_CODE = re.compile(r"`[^`\n]*`")
URL_SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    passed: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)

    def check(self, name: str, problems: list[str], *, warning: bool = False) -> None:
        """Record one check: its problems, or a pass if there are none."""
        if not problems:
            self.passed.append(name)
            return
        target = self.warnings if warning else self.errors
        target.extend(f"[{name}] {problem}" for problem in problems)


def iter_files(root: Path):
    """Yield regular files below root, skipping tool and VCS directories."""
    stack = [root]
    while stack:
        current = stack.pop()
        for entry in sorted(current.iterdir()):
            if entry.is_symlink():
                continue
            if entry.is_dir():
                if entry.name not in SKIP_DIRS:
                    stack.append(entry)
            elif entry.is_file():
                yield entry


def read_text(path: Path) -> str | None:
    """Return the file's text, or None if it is too large or not text."""
    if path.stat().st_size > MAX_TEXT_SCAN_BYTES:
        return None
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def check_registry_fields(repos: list[dict], divisions: dict) -> list[str]:
    problems = []
    for index, repo in enumerate(repos):
        label = repo.get("name", f"entry {index}")
        problems += [f"{label}: missing field '{key}'" for key in REQUIRED_FIELDS if key not in repo]
        for key, allowed in ALLOWED.items():
            if key in repo and repo[key] not in allowed:
                problems.append(f"{label}: {key} '{repo[key]}' is not one of {sorted(allowed)}")
        if repo.get("division") not in divisions:
            problems.append(f"{label}: unknown division '{repo.get('division')}'")
        for key in ("technical_responsibilities", "boundaries", "deliverables"):
            if key in repo and not repo[key]:
                problems.append(f"{label}: '{key}' is empty")
    return problems


def find_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    """Return one dependency cycle as a list of names, or None."""
    state: dict[str, int] = {}
    path: list[str] = []

    def visit(node: str) -> list[str] | None:
        state[node] = 1
        path.append(node)
        for dep in graph.get(node, []):
            if state.get(dep) == 1:
                return path[path.index(dep) :] + [dep]
            if dep in graph and state.get(dep) is None:
                found = visit(dep)
                if found:
                    return found
        path.pop()
        state[node] = 2
        return None

    for name in graph:
        if state.get(name) is None:
            found = visit(name)
            if found:
                return found
    return None


def check_registry(registry: dict, report: Report) -> None:
    repos = registry.get("repositories", [])
    names = [repo.get("name") for repo in repos]
    known = set(names)
    report.check("registry: required fields and allowed values", check_registry_fields(repos, registry["divisions"]))
    report.check("registry: unique repository names", sorted({f"duplicate name '{n}'" for n in names if names.count(n) > 1}))
    report.check(
        "registry: dependencies reference registry entries",
        [
            f"{repo['name']}: {'depends on itself' if dep == repo['name'] else f'unknown dependency {dep!r}'}"
            for repo in repos
            for dep in repo.get("dependencies", [])
            if dep not in known or dep == repo["name"]
        ],
    )
    cycle = find_cycle({repo["name"]: repo.get("dependencies", []) for repo in repos})
    report.check("registry: no circular dependencies", [" -> ".join(cycle)] if cycle else [])
    report.check(
        "registry: license decision recorded for every repository",
        [f"{repo['name']}: no license decision" for repo in repos if not str(repo.get("license_decision", "")).strip()],
    )
    public = sorted(repo["name"] for repo in repos if repo.get("recommended_visibility") == "public")
    report.check(
        "registry: visibility recommendations",
        [] if public == [".github"] else [f"public repositories are {public}; only .github is expected to be public"],
        warning=True,
    )
    report.check(
        "registry: initial repositories other than .github are private",
        [
            f"{repo['name']}: initial repository is not recommended private"
            for repo in repos
            if repo.get("initial_workspace") and repo["name"] != ".github" and repo.get("recommended_visibility") != "private"
        ],
    )


def check_public_registry(public: dict, detailed: dict | None) -> list[str]:
    """The public registry lists public repositories only, with public fields only."""
    problems = []
    by_name = {repo.get("name"): repo for repo in (detailed or {}).get("repositories", [])}
    for index, repo in enumerate(public.get("repositories", [])):
        label = repo.get("name", f"entry {index}")
        problems += [f"{label}: missing field '{key}'" for key in PUBLIC_FIELDS if key not in repo]
        problems += [f"{label}: field '{key}' does not belong in the public registry" for key in repo if key not in PUBLIC_FIELDS]
        if repo.get("recommended_visibility") != "public":
            problems.append(f"{label}: only public repositories are listed in the public registry")
        if detailed is not None:
            source = by_name.get(repo.get("name"), {})
            problems += [
                f"{label}: '{key}' differs from the detailed registry"
                for key in PUBLIC_FIELDS
                if key in repo and repo[key] != source.get(key)
            ]
    problems += [f"top-level key '{key}' does not belong in the public registry" for key in public if key not in ("schema_version", "organization", "notes", "repositories")]
    return problems


def required_files(repo: dict) -> tuple[str, ...]:
    files = COMMON_FILES
    if repo["kind"] in ("python", "platform"):
        files += CODE_FILES
    if repo["kind"] == "python":
        files += PYTHON_FILES
    return files + REQUIRED_BY_NAME.get(repo["name"], ()) + tuple(repo.get("required_files", ()))


def check_markdown_links(path: Path, text: str, root: Path) -> list[str]:
    stripped = MD_INLINE_CODE.sub("", MD_FENCE.sub("", text))
    problems = []
    for target in MD_LINK.findall(stripped) + HTML_REF.findall(stripped):
        if URL_SCHEME.match(target) or target.startswith("#"):
            continue
        relative = unquote(target.split("#")[0])
        if relative and not (path.parent / relative).exists():
            problems.append(f"{path.relative_to(root.parent)}: broken relative link '{target}'")
    return problems


def check_env_example(path: Path, text: str, root: Path) -> list[str]:
    problems = []
    for number, line in enumerate(text.splitlines(), 1):
        if "=" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split("=", 1)
        if value.strip() and SENSITIVE_NAME.search(key):
            problems.append(f"{path.relative_to(root.parent)}:{number}: sensitive variable '{key.strip()}' has a value")
    return problems


def parse_structured(path: Path, text: str, root: Path, yaml_module) -> list[str]:
    label = path.relative_to(root.parent)
    try:
        if path.suffix == ".json":
            json.loads(text)
        elif yaml_module is not None and path.suffix in (".yml", ".yaml"):
            list(yaml_module.safe_load_all(text))
    except Exception as error:  # any parser error is a finding
        return [f"{label}: does not parse: {str(error).splitlines()[0]}"]
    return []


def scan_repository(root: Path, yaml_module) -> dict[str, list[str]]:
    """Scan one repository's files once and return findings by category."""
    found: dict[str, list[str]] = {
        key: [] for key in ("large", "data", "env", "credential", "assigned", "placeholder", "links", "parse", "envexample", "nested", "license")
    }
    for path in iter_files(root):
        label = path.relative_to(root.parent)
        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            found["large"].append(f"{label}: {size / 1024 / 1024:.1f} MB")
        if path.suffix.lower() in DATA_OR_MODEL_SUFFIXES:
            found["data"].append(f"{label}: data, model, archive, or CAD file type")
        if path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
            found["env"].append(f"{label}: environment file must not be in a repository")
        if path.name.upper() in ("LICENSE", "LICENSE.MD", "LICENSE.TXT", "COPYING"):
            found["license"].append(f"{label}: license file present; confirm the founder approved it")
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = read_text(path)
        if text is None:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for name, pattern in CREDENTIAL_PATTERNS.items():
                if pattern.search(line):
                    found["credential"].append(f"{label}:{number}: looks like a {name}")
            if ASSIGNED_SECRET.search(line):
                found["assigned"].append(f"{label}:{number}: a secret-like name is assigned a long literal")
            if path.suffix in CONFIG_SUFFIXES and PLACEHOLDER.search(line):
                found["placeholder"].append(f"{label}:{number}: placeholder value")
        if path.suffix == ".md":
            found["links"] += check_markdown_links(path, text, root)
        if path.suffix in (".json", ".yml", ".yaml"):
            found["parse"] += parse_structured(path, text, root, yaml_module)
        if path.name == ".env.example":
            found["envexample"] += check_env_example(path, text, root)
    for git_dir in root.rglob(".git"):
        if git_dir.parent != root and "node_modules" not in git_dir.parts:
            found["nested"].append(f"{git_dir.parent.relative_to(root.parent)}: nested Git repository")
    return found


def check_agent_files(root: Path) -> list[str]:
    problems = [f"{root.name}/{name}: missing" for name in ("AGENTS.md", "CLAUDE.md") if not (root / name).is_file()]
    claude = root / "CLAUDE.md"
    if claude.is_file() and "AGENTS.md" not in claude.read_text(encoding="utf-8", errors="replace"):
        problems.append(f"{root.name}/CLAUDE.md: does not reference AGENTS.md")
    return problems


def check_codeowners(root: Path) -> list[str]:
    path = root / ".github" / "CODEOWNERS"
    if not path.is_file():
        return []
    active = [line for line in path.read_text(encoding="utf-8").splitlines() if "@" in line and not line.lstrip().startswith("#")]
    return [f"{root.name}/.github/CODEOWNERS assigns owners; confirm each user or team exists"] if active else []


def check_repository(repo: dict, workspace: Path, report: Report, yaml_module) -> None:
    name = repo["name"]
    root = workspace / name
    report.check(f"{name}: required files", [f"{name}/{rel}: missing" for rel in required_files(repo) if not (root / rel).is_file()])
    report.check(f"{name}: coding-agent instructions", check_agent_files(root))
    found = scan_repository(root, yaml_module)
    report.check(f"{name}: no accidental credentials", found["credential"] + found["env"])
    report.check(f"{name}: no secret-like literals", found["assigned"], warning=True)
    report.check(f"{name}: .env.example holds no sensitive values", found["envexample"])
    report.check(f"{name}: no files over {MAX_FILE_BYTES // 1024 // 1024} MB", found["large"])
    report.check(f"{name}: no data, model, archive, or CAD files", found["data"])
    report.check(f"{name}: JSON and YAML parse", found["parse"])
    report.check(f"{name}: relative documentation links resolve", found["links"])
    report.check(f"{name}: no placeholder configuration values", found["placeholder"], warning=True)
    report.check(f"{name}: no nested Git repositories", found["nested"])
    report.check(f"{name}: no unapproved license file", found["license"], warning=True)
    report.check(f"{name}: CODEOWNERS has no unverified owners", check_codeowners(root), warning=True)
    report.notes.append(f"{name}: {'is' if (root / '.git').exists() else 'is not yet'} a Git repository; recommended visibility {repo['recommended_visibility']}")


def check_yaml_mirror(registry: dict, workspace: Path, report: Report, yaml_module) -> None:
    mirror = workspace / "liem-architecture" / "registry" / "repositories.yaml"
    name = "registry: YAML mirror matches the detailed JSON registry"
    if yaml_module is None:
        report.skipped.append(f"{name} (PyYAML is not installed; nothing was installed to run it)")
    elif not mirror.is_file():
        report.skipped.append(f"{name} (mirror file not found)")
    else:
        try:
            same = yaml_module.safe_load(mirror.read_text(encoding="utf-8")) == registry
        except Exception as error:
            report.check(name, [f"mirror does not parse: {error}"])
            return
        report.check(name, [] if same else ["contents differ; regenerate the mirror from the detailed JSON registry"])


def load_yaml_module():
    try:
        import yaml  # optional; never installed by this script
    except ImportError:
        return None
    return yaml


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--workspace", required=True, type=Path, help="Directory containing the repositories side by side.")
    parser.add_argument("--registry", type=Path, help="Detailed registry file. Default: the one in the workspace, if present.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors.")
    parser.add_argument("--quiet", action="store_true", help="Do not list passed checks.")
    return parser.parse_args(argv)


def print_report(report: Report, quiet: bool) -> None:
    sections = [("ERRORS", report.errors), ("WARNINGS", report.warnings), ("SKIPPED CHECKS", report.skipped), ("NOTES", report.notes)]
    if not quiet:
        sections.append(("PASSED", report.passed))
    for title, items in sections:
        if items:
            print(f"\n{title} ({len(items)})")
            for item in items:
                print(f"  {item}")
    print(
        f"\nSummary: {len(report.passed)} checks passed, {len(report.errors)} errors, "
        f"{len(report.warnings)} warnings, {len(report.skipped)} checks skipped."
    )


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    workspace = args.workspace.expanduser().resolve()
    if not workspace.is_dir():
        print(f"error: workspace directory does not exist: {workspace}", file=sys.stderr)
        return 2
    detailed_path = args.registry or workspace.joinpath(*DETAILED_REGISTRY)
    try:
        public = json.loads(PUBLIC_REGISTRY_PATH.read_text(encoding="utf-8"))
        detailed = json.loads(detailed_path.read_text(encoding="utf-8")) if detailed_path.is_file() else None
        if "repositories" not in public or (detailed is not None and not {"divisions", "repositories"} <= set(detailed)):
            raise KeyError("divisions or repositories")
    except (OSError, ValueError, KeyError) as error:
        print(f"error: cannot load the registry: {error}", file=sys.stderr)
        return 2
    if args.registry and detailed is None:
        print(f"error: no registry file at {detailed_path}", file=sys.stderr)
        return 2

    yaml_module = load_yaml_module()
    report = Report()
    if yaml_module is None:
        report.skipped.append("YAML syntax validation (PyYAML is not installed; nothing was installed to run it)")
    report.skipped.append("External URL checks (the validator makes no network requests)")

    report.check("public registry: public repositories and public fields only", check_public_registry(public, detailed))
    if detailed is None:
        report.skipped.append("Detailed registry checks and private repositories (the detailed registry is not in this workspace)")
    else:
        check_registry(detailed, report)
        check_yaml_mirror(detailed, workspace, report, yaml_module)

    missing = []
    for repo in (detailed or public)["repositories"]:
        if (workspace / repo["name"]).is_dir():
            check_repository(repo, workspace, report, yaml_module)
        elif repo.get("initial_workspace"):
            missing.append(f"{repo['name']}: expected in the initial workspace but not found")
    report.check("workspace: expected repository directories", missing)

    print(f"LIEM AI workspace validation\nWorkspace: {workspace}\nRegistry: {detailed_path if detailed else PUBLIC_REGISTRY_PATH}")
    print_report(report, args.quiet)
    return 1 if report.errors or (args.strict and report.warnings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
