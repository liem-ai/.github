# Phase 0 Checklist

Phase 0 establishes the organization foundation. Items under "Prepared
locally" describe files that exist in the local workspace; they are not
published until the founder commits and pushes them. Items under "Manual
actions" can only be done by the founder on GitHub.

The detailed completion report is kept in the private `liem-company`
repository at `planning/PHASE_0_COMPLETION_REPORT.md`.

## Prepared locally

- [x] Organization profile at `profile/README.md`, based on the original README
- [x] Root `README.md` describing this repository
- [x] Brand guidelines and the logo at `profile/assets/liem-logo.png`
- [x] Default community files: contributing, code of conduct, security, support, governance
- [x] Agent instructions: `AGENTS.md` and `CLAUDE.md`
- [x] Issue forms and pull request template
- [x] Workflow templates: Python, documentation, TypeScript, schema validation
- [x] Repository registry (JSON) covering all 28 planned repositories, plus readable documentation
- [x] Development standards
- [x] Access control policy
- [x] Organization, project, and repository publishing guides
- [x] Bootstrap script and validation script
- [x] Baseline scaffolds for the eight initial repositories

## Manual actions for the founder

Items ticked on 2026-12-05 are supported by an audit of the organization on
GitHub carried out on 4 and 5 December 2026. The audit record is kept
privately.

### Publish

- [x] Review and commit the `.github` changes in GitHub Desktop, then push
- [ ] Confirm the profile appears on the organization page, with the logo and diagram, in light and dark themes
- [x] Create and publish `liem-architecture` as private
- [x] Create and publish `liem-company` as private
- [x] Create and publish `liem-core`, `liem-vision`, `liem-data`, `liem-bench`, `liem-tools`, `liem-platform` as private
- [x] Confirm each new repository shows as Private on github.com
- [x] Check the Actions tab of each Python repository after its first push

### Configure the organization

- [x] Require two-factor authentication for all members
- [x] Set base permissions to "No permission"
- [ ] Restrict repository creation, visibility change, forking, and deletion (visibility change, private forking and deletion are restricted; repository creation is not fully restricted)
- [x] Confirm the default branch name is `main` (all nine repositories use `main`)
- [x] Restrict GitHub Actions to selected actions with read-only default permissions
- [x] Enable Dependabot alerts
- [x] Enable private vulnerability reporting on `.github`, if available
- [x] Protect `main` on `.github` with a ruleset, if the plan allows
- [x] Record which settings the current plan did not allow

### Project management

- [x] Create the project "LIEM AI — Master Development Roadmap"
- [x] Add the status options, custom fields, and views
- [x] Load the backlog (issues were created directly in each repository and added to the project)

### Decisions only the founder can make

- [ ] Legal entity and ownership of the work (with legal counsel)
- [ ] Contribution agreement for future collaborators
- [ ] Separation from any university or employer resources
- [ ] A public contact address for security reports and conduct concerns
- [ ] Whether any repository will ever receive an open-source license
- [ ] Replace workflow action version tags with reviewed commit SHAs

## Exit criteria

Phase 0 is complete when every item under "Publish" and "Configure the
organization" is ticked or explicitly deferred with a reason, the validator
reports no errors, and the open decisions are recorded in the `liem-company`
decision log.
