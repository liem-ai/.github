# Repository Bootstrap and Publishing

How to generate local repository scaffolds and publish them to the LIEM AI
organization with GitHub Desktop. The scripts never run Git; every Git step
below is manual.

## 1. Workspace layout

Repositories sit side by side in one parent directory:

```text
<workspace>/
├── .github/
├── liem-company/
├── liem-architecture/
├── liem-core/
├── liem-vision/
├── liem-data/
├── liem-bench/
├── liem-tools/
└── liem-platform/
```

The workspace directory can have any name and may contain unrelated
folders; the scripts only look at directories named in the registry. No
repository is nested inside another.

## 2. Generate baseline scaffolds

Run from the `.github` repository. Python 3.11 or newer, standard library
only, no network access.

```bash
# 1. Preview. Writes nothing.
python scripts/bootstrap_workspace.py --workspace .. --initial --dry-run

# 2. Create the eight initial repositories.
python scripts/bootstrap_workspace.py --workspace .. --initial

# Or create specific repositories from the registry.
python scripts/bootstrap_workspace.py --workspace .. --repos liem-agents,liem-verify
```

On Windows use `py` in place of `python` if needed, and a path such as
`--workspace C:\Users\you\LIEM-AI`.

Behaviour:

- `--workspace` is required and must already exist. The script refuses a
  workspace that is inside a Git repository, so it cannot nest repositories.
- Only repositories named with `--repos`, or the initial set with
  `--initial`, are touched. `.github` is never generated.
- Existing files are never overwritten or deleted. An existing file with
  identical content is reported as **skipped**; one with different content
  is reported as a **conflict** and left untouched.
- Running it again creates nothing new. After repository files have been
  customised, conflicts in the report are expected and harmless.

What it generates is the shared baseline only: `README.md`, `AGENTS.md`,
`CLAUDE.md`, `.gitignore`, `.editorconfig`, and for code repositories the
contribution, security, changelog, environment example, packaging, test, and
CI files. Repository-specific documentation is written by hand and is not
embedded in the script, because this repository is public.

## 3. Validate

```bash
python scripts/validate_workspace.py --workspace ..
```

The validator is read-only and offline. Exit code `0` means no errors
(warnings may remain), `1` means errors were found, `2` means it could not
run. Add `--strict` to treat warnings as errors.

## 4. Publish the existing `.github` repository

1. Open **GitHub Desktop** and select the `.github` repository.
2. Review every changed file in the **Changes** tab. This repository is
   public: confirm nothing confidential is included.
3. Enter the commit message, click **Commit to main**, then **Push origin**.
4. Open the organization page on github.com and confirm the profile appears.

## 5. Publish each new repository

Repeat for each scaffold directory. Publish `liem-architecture` and
`liem-company` first so that references from the other repositories resolve
for readers.

1. In GitHub Desktop choose **File > Add Local Repository...** and select
   the directory, for example `liem-core`.
2. Desktop reports that the directory is not a Git repository and offers
   **create a repository**. Click it.
3. In the dialog:
   - **Name:** the directory name exactly, for example `liem-core`.
   - **Local path:** the workspace directory (so that path plus name equals
     the existing directory).
   - **Initialize this repository with a README:** leave **unchecked**. A
     README already exists.
   - **Git ignore:** None. A `.gitignore` already exists.
   - **License:** None. Do not add a license (see `GOVERNANCE.md`).
4. Click **Create Repository**. The generated files appear as changes. If
   Desktop created its own initial commit, your files are simply the next
   commit.
5. Review the file list. Confirm there are no `.env` files, datasets, model
   files, or customer documents.
6. Enter the suggested commit message and click **Commit to main**.
7. Click **Publish repository**. In the dialog:
   - **Organization:** the LIEM AI organization.
   - **Keep this code private:** **checked**.
   - **Description:** from [`REPOSITORY_REGISTRY.md`](REPOSITORY_REGISTRY.md).
8. On github.com, confirm the repository is marked **Private**.

All eight initial repositories are recommended **private**.

## 6. After publishing

- Python repositories contain an active CI workflow that lints and runs the
  scaffold's tests. Check the **Actions** tab after the first push.
- `liem-company` and `liem-platform` have no active workflow, because they
  have nothing to build or test yet.
- Apply the settings in [`ORGANIZATION_SETUP.md`](ORGANIZATION_SETUP.md).

## 7. Adding a repository later

1. Write an ADR in `liem-architecture` for the new repository or scope change.
2. Add or update its entry in the private registry in `liem-architecture`,
   and regenerate its YAML mirror. If the repository is public, also add it
   to `registry/repositories.json` here.
3. Run the validator.
4. Generate the scaffold with `--repos <name>`, write its specific
   documentation, and publish it as above.
