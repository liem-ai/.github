# Contributing to LIEM AI

This is the default contribution guide for every LIEM AI repository that does
not provide its own.

## Who can contribute

LIEM AI is a commercial initiative in research and development. Most
repositories are private and proprietary. At present:

- Contributions are accepted only from people who have been given access by an
  organization owner.
- Ownership of contributions must be agreed in writing with the founder
  **before** any external collaborator contributes. No such agreement template
  exists yet; see [`GOVERNANCE.md`](GOVERNANCE.md).
- Unsolicited pull requests to public repositories may be closed without
  review until a contribution agreement process exists.

## Before you start

1. Read the repository's `README.md` and `AGENTS.md`. `AGENTS.md` applies to
   people as well as to AI coding agents.
2. Read [`docs/DEVELOPMENT_STANDARDS.md`](docs/DEVELOPMENT_STANDARDS.md).
3. For anything that touches an interface between repositories, read the
   relevant specification in the `liem-architecture` repository.

## Workflow

1. Open or pick an issue that describes the change and its acceptance criteria.
2. Work on a short-lived branch; do not commit directly to `main`.
3. Keep the change inside one repository's boundaries. If other repositories
   must change, say so in the issue and the pull request.
4. Architectural or interface changes need an accepted ADR first.
5. Add or update tests and documentation in the same pull request.
6. Run the repository's checks locally and report their real outcome.
7. Open a pull request using the template. At least one review is expected
   once the organization has more than one maintainer.

## Commit messages

Use the form `<type>: <description>` with one of `feat`, `fix`, `refactor`,
`docs`, `test`, `chore`, `perf`, `ci`. Explain why in the body when the reason
is not obvious.

## Non-negotiable rules

- No secrets, credentials, customer data, proprietary engineering files,
  datasets, or model checkpoints in any repository.
- No fabricated results. Benchmark numbers, evaluation outcomes, and capability
  claims must be real measurements with recorded configuration.
- No stub or mock presented as working functionality.
- No new dependency, model, or dataset without a license review.
- No open-source license added to a repository without founder approval.

## Reporting security issues

Do not use public issues. Follow [`SECURITY.md`](SECURITY.md).
