# AGENTS.md: .github

Canonical instructions for AI coding agents and human contributors working in
the LIEM AI `.github` repository. `CLAUDE.md` defers to this file.

## 1. What this repository is

The organization configuration repository. It is **public**. It contains the
organization profile, default community files, issue and pull request
templates, workflow templates, the repository registry, shared standards, and
two workspace scripts.

Boundaries:

- Nothing confidential, ever: no business strategy, proprietary architecture,
  customer information, financial plans, or unpublished research detail.
  That content belongs in `liem-company` or `liem-architecture`.
- No product, model, or research code.
- No claims about customers, funding, partnerships, employees, benchmarks, or
  released products. LIEM AI is in research and development; say so.
- No unverified links, contact addresses, social accounts, or status badges.

Because this repository is public, treat every edit as a publication.

## 2. Before you change anything

1. Read this file, `README.md`, and `docs/DEVELOPMENT_STANDARDS.md`.
2. If the change affects the repository ecosystem, read the detailed
   registry in the private `liem-architecture` repository. The registry in
   this repository lists public repositories only.
3. For anything that depends on technical architecture, read the relevant
   document in the `liem-architecture` repository; do not restate
   architecture here.

## 3. Git and GitHub

An agent working for the founder may commit, push, and merge.

- This repository is public, so a push is a publication. Get the founder's
  approval before adding or changing content here.
- Run the validator before committing. Use `<type>: <description>` commit
  messages, and list every push to the founder.
- Ask first before rewriting history or deleting a branch.
- Never create repositories, issues, projects, pull requests, or releases,
  and never change organization or repository settings, visibility included.
- Never modify a `.git` directory by hand.
- Never claim that something was committed or pushed unless it was.

## 4. Registry and standards

- `registry/repositories.json` here lists **public repositories only**, with
  their name, description, kind, visibility and status. Never add a private
  or planned repository to it, or any other field.
- The detailed registry is private and canonical in `liem-architecture`.
  Repository names must be unique, dependencies must reference registry
  entries, and the dependency graph must stay acyclic. After editing it,
  regenerate its YAML mirror and run the validators.
- Adding, removing, or re-scoping a repository is an architectural change:
  it needs an ADR in `liem-architecture` first.

## 5. Scripts

- `scripts/` is Python standard library only, with no network access and no
  Git operations.
- `bootstrap_workspace.py` must never overwrite or delete a file and must
  stay idempotent. It must not embed confidential content.
- `validate_workspace.py` must stay read-only.
- Run both after changing either and report the real output.

## 6. Workflow templates

- Minimal `permissions`. No `pull_request_target`. No secrets. No deployment
  or publishing steps.
- A template must only run checks that the adopting repository can pass with
  the files the template's `filePatterns` require.

## 7. Honesty, security, and care

- Never fabricate results, facts, or capabilities; describe planned work as
  planned.
- No secrets or credentials in any file.
- Do not install software or dependencies, and do not make network requests.
- Do not delete or overwrite files unrelated to the task.
- Keep relative links working; the validator checks them.

## 8. Issue-driven work

Work in this repository is tracked as GitHub issues with a stable identifier
of the form `ORG-NNN`. They are listed in
[`docs/DEVELOPMENT_BACKLOG.md`](docs/DEVELOPMENT_BACKLOG.md).

- Before substantive work, read this file, `README.md`, and the issue. Name
  the issue identifier, the intended deliverables, the checks you will run,
  and what is out of scope.
- Stay within the issue's scope. Do not refactor unrelated content.
- Report only checks you ran and results you observed.
- Finish with: the issue identifier, a summary, files created and modified,
  the checks run and their real results, an assessment against the issue's
  acceptance criteria, known limitations, remaining work, a suggested commit
  message, and a suggested issue status update.
- Never close an issue or change a project status unless separately and
  explicitly authorized.
- Planning for the private repositories is not recorded or referenced here.
  Do not copy issue lists, dependency data, budgets, research plans, or
  security configuration from a private repository into this one.
