# GitHub Project Setup

Manual setup of the organization-level GitHub Project used to plan LIEM AI
development. This guide was written before the project existed and is kept
as the original proposal; the founder has since created the project, and its
configuration differs from this proposal in places (fields and views). When
written, nothing here had been created remotely. GitHub Projects is
available to organizations on the Free plan; confirm any limits on the
current pricing page.

## 1. Create the project

1. Open the organization page, then **Projects > New project**.
2. Choose the **Table** layout.
3. Name it exactly: **LIEM AI — Master Development Roadmap**
4. Open the project's **Settings**. Set visibility to **Private** and add a
   short description. Do not make it public: backlog items describe
   unreleased plans.

## 2. Status field

Edit the built-in **Status** field so it has these options, in this order:

| Status | Meaning |
|---|---|
| Backlog | Identified, not yet scheduled |
| Research | Open question being investigated before the work can be planned |
| Planned | Scoped, with acceptance criteria, ready to start |
| In Progress | Being worked on |
| Review | Awaiting review |
| Testing | Being verified against its acceptance criteria |
| Blocked | Cannot proceed; the blocking item is named in Dependency |
| Completed | Acceptance criteria met |
| Released | Included in a release or published deliverable |

## 3. Custom fields

Add these under **Settings > Custom fields** (or the **+** in the table
header).

| Field | Type | Options or format |
|---|---|---|
| Repository | Single select | The repository names from the registry. Start with the nine initial ones. (Issues also carry their repository automatically; this field lets draft items be assigned too.) |
| Division | Single select | A Foundation Model Research; B Intelligence Infrastructure; C Commercial Products; D Developer and Research Ecosystem; E Company and Infrastructure |
| Development phase | Single select | Phase 0 through Phase 8 |
| Priority | Single select | P0 Critical; P1 High; P2 Medium; P3 Low |
| Component | Text | Component name from `liem-architecture` `registry/components.yaml` |
| Risk | Single select | Low; Medium; High |
| Target milestone | Single select | The nine milestones in section 4 |
| Estimated effort | Number | Ideal days. An estimate, never a commitment |
| Actual effort | Number | Ideal days, recorded on completion |
| Dependency | Text | Titles or links of items this depends on |
| Acceptance criteria | Text | Verifiable conditions for completion |
| Business value | Single select | Low; Medium; High; Critical |

## 4. Milestones

Use the **Target milestone** field for the cross-repository view:

- Phase 0 — Organization Foundation
- Phase 1 — Master Architecture
- Phase 2 — Foundation Model Baselines
- Phase 3 — Engineering Intelligence
- Phase 4 — Integrated Prototype
- Phase 5 — Enterprise Integration
- Phase 6 — Commercial Validation
- Phase 7 — Proprietary Model Expansion
- Phase 8 — Company Expansion

GitHub's own milestones belong to a single repository. If you also want them,
create the same milestone names in each repository under **Issues >
Milestones**, without due dates until dates are real commitments.

## 5. Views

| View | Layout | Configuration |
|---|---|---|
| Roadmap by phase | Table | Group by Development phase; sort by Priority |
| Board | Board | Columns by Status |
| By repository | Table | Group by Repository; filter out Completed and Released |
| Blocked and at risk | Table | Filter: Status is Blocked, or Risk is High |
| Current phase | Board | Filter: Development phase is the active phase |

## 6. Load the initial backlog

The proposed backlog for Phases 0 to 2 is a CSV file in the private
`liem-architecture` repository: `roadmap/INITIAL_BACKLOG.csv`. It is kept
there, not in this public repository, because it describes unreleased plans.

Columns: Title, Description, Repository, Phase, Priority, Dependencies,
Deliverable, Acceptance criteria, Implementation status.

GitHub Projects has no CSV import in the web interface. Two manual options:

**Option A: real issues (recommended once repositories are published).**
For each row, open the named repository, create an issue with the feature
request form, paste the description and acceptance criteria, and add it to
the project from the issue's sidebar. Then set the project fields.

**Option B: draft items first.** Open the CSV in a spreadsheet, copy the
Title column, and paste into the empty row at the bottom of the project's
table view; each line becomes a draft item. Fill the fields from the CSV and
convert a draft into an issue when work is about to start. Confirm that
multi-line paste behaves this way in the current interface before relying
on it.

Mapping from CSV columns to project fields:

| CSV column | Project field |
|---|---|
| Title | Title |
| Description | Issue body |
| Repository | Repository |
| Phase | Development phase and Target milestone |
| Priority | Priority |
| Dependencies | Dependency |
| Deliverable | Issue body |
| Acceptance criteria | Acceptance criteria |
| Implementation status | Status |

## 7. Working agreements

- Every item has acceptance criteria before it moves to Planned.
- Research items end with a written finding and a decision, not with code.
- An item moves to Completed only when its acceptance criteria are verified;
  record how.
- Estimated effort is for planning only. No timeline or cost in this project
  is a commitment.
- Review the board at least weekly, and review the Blocked view first.

## 8. Optional automation (verify)

Built-in project workflows can set Status when an item is added, closed, or
merged. Enable only the ones that match the statuses above, and check which
workflows the current plan includes.
