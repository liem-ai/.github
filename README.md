# LIEM AI organization configuration

This is the special `.github` repository of the LIEM AI organization. It is
**public**. It holds the organization profile, the default community files
that GitHub applies to repositories without their own, and the shared
engineering standards for the LIEM AI repository ecosystem.

The public organization profile is [`profile/README.md`](profile/README.md).

> LIEM AI is in early research and development. This repository contains no
> product, model, or research code, and nothing confidential.

## Contents

| Path | Purpose |
|---|---|
| [`profile/README.md`](profile/README.md) | Public organization profile |
| [`profile/assets/`](profile/assets) | Brand assets used by the profile |
| [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md), [`SECURITY.md`](SECURITY.md), [`SUPPORT.md`](SUPPORT.md), [`GOVERNANCE.md`](GOVERNANCE.md) | Organization-wide default community and policy files |
| [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) | Instructions for AI coding agents working in this repository |
| [`ISSUE_TEMPLATE/`](ISSUE_TEMPLATE), [`PULL_REQUEST_TEMPLATE.md`](PULL_REQUEST_TEMPLATE.md) | Default issue forms and pull request template |
| [`workflow-templates/`](workflow-templates) | GitHub Actions workflow templates offered to organization repositories |
| [`registry/repositories.json`](registry/repositories.json) | Machine-readable list of the organization's public repositories |
| [`docs/`](docs) | Standards, registry documentation, and manual setup guides |
| [`scripts/`](scripts) | Workspace bootstrap and validation scripts (standard-library Python) |

## Documentation

- [Brand guidelines](docs/BRAND_GUIDELINES.md)
- [Development standards](docs/DEVELOPMENT_STANDARDS.md)
- [Repository registry](docs/REPOSITORY_REGISTRY.md)
- [Repository bootstrap and publishing](docs/REPOSITORY_BOOTSTRAP.md)
- [Organization setup guide](docs/ORGANIZATION_SETUP.md)
- [Access control](docs/ACCESS_CONTROL.md)
- [GitHub Project setup](docs/GITHUB_PROJECT_SETUP.md)
- [Phase 0 checklist](docs/PHASE_0_CHECKLIST.md)
- [Development backlog for this repository](docs/DEVELOPMENT_BACKLOG.md)

## Scripts

Both scripts use only the Python standard library, make no network requests,
and perform no Git operations. They read a private registry from the
workspace; without it, the validator checks public repositories only and the
bootstrap script does nothing.

```bash
# Preview, then create, baseline scaffolds beside this repository
python scripts/bootstrap_workspace.py --workspace .. --initial --dry-run
python scripts/bootstrap_workspace.py --workspace .. --initial

# Validate the local workspace (read-only)
python scripts/validate_workspace.py --workspace ..
```

## What does not belong here

Business strategy, proprietary architecture, customer information, financial
plans, credentials, datasets, and model weights. See
[`docs/ACCESS_CONTROL.md`](docs/ACCESS_CONTROL.md) for where each kind of
content lives.

## Licensing

No license is granted for the contents of this repository. See
[`GOVERNANCE.md`](GOVERNANCE.md).
