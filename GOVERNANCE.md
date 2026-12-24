# Governance

How decisions are made in the LIEM AI organization at its current stage.

## Current structure

LIEM AI is a founder-led initiative in research and development. The founder
is the organization owner and the final decision-maker on technical, product,
security, and licensing matters. This document makes no statement about legal
incorporation, trademarks, patents, or other rights; those are tracked
privately and nothing here should be read as a claim that they exist.

## How decisions are recorded

| Kind of decision | Where it is recorded |
|---|---|
| Architecture and cross-repository interfaces | ADRs in the `liem-architecture` repository |
| Decisions local to one repository | ADRs in that repository's `docs/adr/` |
| Business, product, legal, and financial decisions | The private `liem-company` repository |
| Organization-wide engineering standards | [`docs/DEVELOPMENT_STANDARDS.md`](docs/DEVELOPMENT_STANDARDS.md) |
| The set of repositories and their boundaries | A private registry. Public repositories are listed in [`registry/repositories.json`](registry/repositories.json) |

An architectural change is written as an ADR and accepted **before** it is
implemented. Silent architectural change is not permitted, by people or by AI
coding agents.

## Repository rules

- A repository is created only if it is in the private registry. To add
  one, update that registry first, including its boundaries and dependencies.
- Repositories are private by default. Only `.github` is public.
- Dependencies between repositories must remain acyclic.
- AI coding agents working for the founder may commit, push, and merge under
  the rules in each repository's `AGENTS.md`. They ask the founder before
  publishing content here, rewriting history, or deleting a branch.

## Intellectual property and licensing

- Proprietary by default. A repository without a license file grants no
  rights to others; that is the intended state.
- No open-source license is added to any repository without the founder's
  explicit approval.
- Each third-party dependency, model weight, dataset, research paper, and
  other asset needs its own license review before use, and again before
  commercial use.
- Ownership of contributions must be established in writing before any
  external collaborator is given access.
- Resources belonging to a university or another employer are kept separate
  from LIEM AI's commercial development unless appropriate authorization has
  been obtained.

## Integrity

LIEM AI does not publish or record fabricated customers, partnerships,
funding, results, or capabilities, in public or internal documents.
Unimplemented functionality is described as planned.

## Changing this document

Changes are proposed by pull request and approved by the founder. As the
team grows, this document should define maintainer roles, review
requirements, and an escalation path; none of that exists yet.
