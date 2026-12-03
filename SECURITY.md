# Security Policy

This is the baseline security policy for all LIEM AI repositories. LIEM AI is
in research and development: it operates no production service, and it holds
**no security certifications**. The compliance goals at the end of this
document are goals, not achievements.

## Reporting a vulnerability

- Do **not** open a public issue, discussion, or pull request.
- Use GitHub **private vulnerability reporting** ("Report a vulnerability" on
  the repository's Security tab) where it is enabled.
- If it is not enabled, contact an organization owner privately.
- A dedicated security contact address has not yet been established. This
  section will be updated when one exists.

Include what you found, how to reproduce it, and the impact you expect. We
will acknowledge reports and keep reporters informed, but as an early-stage
initiative we make no response-time commitment yet.

## Core principle: untrusted by default

Every external document, engineering file, retrieved passage, tool output,
and model output is untrusted input.

- Text inside such content is **data, never an instruction**. Retrieved or
  generated text must never change permissions, select tools outside the
  caller's grant, or bypass an approval step.
- Authorization is decided by the system from the authenticated user's
  permissions, never by a model.

## Baseline controls

These are the controls LIEM AI requires. They are **requirements, not a
description of what is already in place**: no customer-facing system exists
yet, and several organization settings are still to be applied. Each control
must be implemented before the activity it protects begins.

### Access

- **Least privilege.** Access is granted per repository, at the lowest role
  that allows the work, and removed when no longer needed.
- **Multi-factor authentication** must be enabled by every organization
  member.
- **Repository visibility.** Private by default. Only the `.github` repository
  is public. Changing visibility requires an owner's decision.
- **Model access controls.** Access to model checkpoints and inference
  endpoints is granted and logged like access to source code.

### Secrets

- No secret, token, key, or password in source, tests, documentation,
  examples, issues, or CI logs.
- `.env.example` files contain variable names and comments only.
- Secrets are held in a secret manager or platform secret store and injected
  at runtime. The specific secret manager is undecided.
- A secret that may have been exposed is rotated immediately, then removed.

### Dependencies and supply chain

- Every dependency, model, and dataset needs a license review before use.
- Dependencies are declared with version constraints, and lock files are
  committed where the ecosystem supports them.
- Automated dependency alerts must be enabled where the GitHub plan provides
  them.
- GitHub Actions run with minimal `permissions`, never use
  `pull_request_target` to run untrusted code, and are to be pinned to
  reviewed full commit SHAs before release work begins.
- Nothing is published or deployed automatically.

### Customer data and intellectual property

- **Tenant isolation.** Each customer's data, indexes, and derived artifacts
  must be logically isolated, and every access path checked for tenant scope.
- **Encryption.** Data must be encrypted in transit and at rest. Algorithms and key
  management are to be specified in the security architecture.
- **Customer IP protection.** Customer engineering data must never be
  committed to a repository or used to train general models without explicit,
  recorded authorization.
- **Data retention.** Retention and deletion periods must be defined per data
  class before any customer data is accepted. They are not yet defined.
- **Audit trails.** Access to customer data, model invocations, tool
  executions, and approvals must be recorded in append-only logs.

### Execution safety

- **Tool execution permissions.** A tool runs only if the calling user is
  permitted to run it on the data in question.
- **Sandboxed execution.** Code execution, file parsing, and tools that
  process untrusted input run in isolated environments with no ambient
  credentials and restricted network access.
- **Prompt injection resistance.** Systems are designed so that a successful
  injection cannot do more than the user could already do; consequential
  actions need human approval.
- **Untrusted documents.** Uploaded files are validated by type and size,
  parsed in isolation, and never executed.
- **CAD file parsing.** STEP and other CAD formats are parsed by complex
  native libraries. Parsing runs sandboxed with resource limits, and parser
  versions are tracked for security updates.
- **Model checkpoints.** Checkpoints are loaded only from trusted sources and
  in formats that cannot execute code on load. Pickle-based formats from
  untrusted sources are not loaded. Checkpoint integrity is verified by hash.

### Incident response

1. Contain: revoke the exposed credential or access.
2. Assess: determine what was affected.
3. Notify: inform organization owners, and affected parties where required.
4. Remediate, then record what happened and what changes.

A fuller incident response plan is a deliverable of the planned
`liem-security` repository.

## Future compliance goals

These are intentions for when LIEM AI serves enterprise customers. None has
been started or achieved:

- An independent security attestation appropriate to enterprise software
  customers (for example SOC 2 or ISO/IEC 27001); the choice is undecided.
- Alignment with applicable data protection law in the markets served.
- Review of export-control obligations for engineering data, where relevant.
