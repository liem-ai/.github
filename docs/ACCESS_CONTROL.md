# Access Control

Who may see and change what in the LIEM AI organization, and where each kind
of content belongs. This is a policy document; applying it is a manual task
described in [`ORGANIZATION_SETUP.md`](ORGANIZATION_SETUP.md).

## Principles

1. **Least privilege.** Grant the lowest role that allows the work, on the
   fewest repositories, for as long as it is needed.
2. **Private by default.** Only `.github` is public.
3. **Two-factor authentication** for every member and outside collaborator.
4. **Access follows agreements.** Nobody outside the founder receives access
   before contribution ownership and confidentiality terms are agreed.
5. **Review regularly.** Membership and access are reviewed at least each
   quarter and whenever someone's role changes.

## Where content belongs

| Content | Repository | Visibility |
|---|---|---|
| Public profile, shared standards, templates | `.github` | Public |
| Business strategy, finance, legal, pricing, hiring | `liem-company` | Private, most restricted |
| Architecture, specifications, contracts, ADRs | `liem-architecture` | Private |
| Model research code | `liem-core`, `liem-vision` | Private |
| Data tooling, manifests, dataset cards (never the data) | `liem-data` | Private |
| Benchmarks and measured results | `liem-bench` | Private |
| Deterministic engineering tools | `liem-tools` | Private |
| Product code | `liem-platform` | Private |
| Credentials and secrets | A secret manager, never a repository | Not applicable |
| Datasets, model checkpoints | Controlled artifact storage (pending), never a repository | Not applicable |
| Customer data | Customer-isolated storage (pending), never a repository | Not applicable |

The recommended visibility of each planned repository is recorded in a
private registry. Public repositories are listed in
[`registry/repositories.json`](../registry/repositories.json).

## Access tiers

These tiers describe intent. The teams do not exist yet.

| Tier | Repositories | Intended access |
|---|---|---|
| 0: Public | `.github` | Everyone can read; only owners and designated maintainers write |
| 1: Engineering | Technical repositories | Members working on that repository: write. Other engineers: read where useful |
| 2: Architecture | `liem-architecture` | All engineers: read. Architecture maintainers: write |
| 3: Confidential | `liem-company` | Founder and explicitly named people only |

## Planned team structure

Create teams only when there are people to put in them.

| Team | Purpose | Repository access |
|---|---|---|
| `owners` (organization role) | Organization administration | All; kept to the smallest possible number |
| `research` | Model research | Write: `liem-core`, `liem-vision`, later Division A repositories. Read: `liem-data`, `liem-bench`, `liem-architecture` |
| `data` | Data engineering and governance | Write: `liem-data`. Read: `liem-architecture` |
| `evaluation` | Benchmarks | Write: `liem-bench`. Read: research and data repositories |
| `engineering-tools` | Deterministic tools | Write: `liem-tools`. Read: `liem-architecture` |
| `platform` | Product engineering | Write: `liem-platform`. Read: `liem-architecture`, `liem-tools` |
| `architecture` | Architecture maintainers | Write: `liem-architecture` |
| `security` | Security review | Read: all technical repositories. Write: `liem-security` when it exists |

## Role guidance

- **Base permission** for organization members: `No permission`, so that
  access to each private repository is granted deliberately.
- **Admin** on a repository: owners only.
- **Outside collaborators:** per repository, time-limited, never on
  `liem-company`.
- **Machine accounts and tokens:** fine-grained tokens scoped to single
  repositories with the minimum permissions and an expiry date. No classic
  tokens with broad scope.

## AI coding agents

- An agent working for the founder may commit, push and merge after the
  repository's checks pass. For the public `.github` repository it gets the
  founder's approval of the content first.
- An agent is given only the repositories needed for its task. Do not open
  `liem-company` in a session that does not need it.
- An agent lists every push to the founder. It asks first before rewriting
  history or deleting a branch, and it never creates repositories, pull
  requests or releases or changes settings.

## Onboarding and offboarding

Onboarding: agreements signed, two-factor authentication confirmed, added to
the minimum set of teams, pointed to `CONTRIBUTING.md` and the development
standards.

Offboarding, on the day access should end: remove from the organization,
revoke tokens and deploy keys the person created, rotate any shared secret
they could read, and review recent activity.
