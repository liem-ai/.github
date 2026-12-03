# Organization Setup Guide

Manual configuration of the LIEM AI GitHub organization through the GitHub
website. Nothing in this guide has been applied automatically.

**About plans.** GitHub changes which features each plan includes. This guide
marks each step as one of:

- **Free:** expected to be available to an organization on the Free plan.
- **Verify:** availability depends on the plan or on repository visibility;
  confirm on GitHub's current pricing and documentation pages before relying
  on it.

Menu names are given as they were at the time of writing and may have moved.

## 1. Verify the organization profile (Free)

1. Commit and push this repository with GitHub Desktop.
2. Open the organization's main page. The content of `profile/README.md`
   should appear under the organization name. This works only while the
   `.github` repository is public.
3. In **Settings > General**, set the display name, and a description. Leave
   the URL, email, and social fields empty until verified ones exist.
4. Optional: upload an organization avatar.

## 2. Membership security (Free)

1. **Settings > Authentication security:** enable **Require two-factor
   authentication for everyone in the organization.** Members without it are
   removed, so confirm your own account has it enabled first, with recovery
   codes stored safely.
2. **People:** keep the number of owners minimal. A single owner is a
   lockout risk; once a second trusted person exists, consider a second owner.
3. Review **People > Outside collaborators** and **Pending invitations**.

## 3. Member privileges (Free)

**Settings > Member privileges:**

| Setting | Recommended value |
|---|---|
| Base permissions | No permission |
| Repository creation | Disabled for members (owners create repositories from the registry) |
| Repository forking of private repositories | Disabled |
| Repository visibility change | Disabled for members |
| Repository deletion and transfer | Disabled for members |
| Pages creation | Disabled until needed |

## 4. Repository defaults (Free)

1. **Settings > Repository > Repository defaults:** default branch name
   `main`.
2. Create repositories **private**. Only `.github` is public.
3. For each new repository, set the description from
   [`REPOSITORY_REGISTRY.md`](REPOSITORY_REGISTRY.md).
4. In each repository's **Settings > General**, consider: disable wikis and
   discussions unless used; enable "Automatically delete head branches";
   allow squash merging and disable the merge methods you do not use.

## 5. Branch protection and rulesets (Verify)

Protecting `main` is strongly recommended, but for **private** repositories
branch protection rules and rulesets have historically required a paid plan,
while public repositories have them on Free. Check what the current plan
allows.

If available for the repository:

1. **Settings > Rules > Rulesets > New branch ruleset**, target the default
   branch.
2. Enable: restrict deletions, block force pushes, require a pull request
   before merging, and require status checks to pass once the repository has
   an active CI workflow.
3. Do not require approving reviews while there is only one person; a sole
   maintainer cannot approve their own pull request. Add the requirement when
   a second reviewer exists.

If not available on the current plan, follow the same rules by convention:
no direct commits to `main` beyond the initial scaffold commit, and no force
pushes. The `.github` repository is public, so protect it first.

## 6. Pull request practices (Free)

- Every change after the initial commit goes through a pull request, even
  with one maintainer; it gives CI a place to run and leaves a review record.
- The default pull request template in this repository applies to any
  repository without its own.
- `CODEOWNERS` files in the scaffolds contain no owners yet. Add real
  usernames or teams only when they exist. Enforcing code owner review on
  private repositories is a **Verify** item.

## 7. Security features

| Feature | Status | Notes |
|---|---|---|
| Dependency graph and Dependabot alerts | Free (verify) | Enable under **Settings > Advanced Security** (formerly "Code security and analysis") for all repositories |
| Dependabot security updates | Free (verify) | Enable once repositories have real dependencies |
| Private vulnerability reporting | Verify | Historically available for public repositories; enable it on `.github` |
| Secret scanning and push protection | Verify | Historically free for public repositories and a paid add-on for private ones |
| Code scanning | Verify | Historically free for public repositories and paid for private ones |

Because secret scanning may not cover private repositories on the current
plan, the local validator's credential check and careful review before each
commit are the working safeguards for now.

## 8. GitHub Actions permissions (Free)

**Settings > Actions > General:**

1. **Policies:** allow only selected actions: those created by GitHub, plus
   an explicit allow-list. Extend the list deliberately.
2. **Workflow permissions:** "Read repository contents and packages
   permissions" as the default.
3. Leave "Allow GitHub Actions to create and approve pull requests"
   unchecked.
4. **Fork pull request workflows:** require approval for all outside
   collaborators.

Private repositories on the Free plan have a monthly Actions minutes
allowance (**Verify** the current figure under **Settings > Billing**). The
scaffold workflows are small, but keep an eye on usage.

Workflow templates in this repository appear under **Actions > New workflow**
in organization repositories, in a section named for the organization.

## 9. Teams and repository access (Free)

Teams are available on the Free plan, but create them only when there are
people to add. The planned structure and access tiers are in
[`ACCESS_CONTROL.md`](ACCESS_CONTROL.md).

## 10. Create the GitHub Project (Free)

Follow [`GITHUB_PROJECT_SETUP.md`](GITHUB_PROJECT_SETUP.md).

## 11. Publish the initial repositories

Follow [`REPOSITORY_BOOTSTRAP.md`](REPOSITORY_BOOTSTRAP.md).

## 12. Record what was done

Tick the items in [`PHASE_0_CHECKLIST.md`](PHASE_0_CHECKLIST.md) as each
manual step is completed, and note any setting that the current plan did not
allow.
