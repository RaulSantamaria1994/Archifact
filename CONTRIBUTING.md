# Contributing

This file explains **how any change is made** in the repository. It applies equally to people and to AI agents.
The non-negotiable rules are in the [constitution](.specify/memory/CONSTITUTION.md); this file has the step-by-step procedure.

## Contents
1. [Before you start](#1-before-you-start)
2. [Initial GitHub setup (once)](#2-initial-github-setup-once)
3. [Change types](#3-change-types)
4. [Branch workflow](#4-branch-workflow)
5. [Names of branches, commits and pull requests](#5-names-of-branches-commits-and-pull-requests)
6. [Review and merge](#6-review-and-merge)
7. [Changes that are not in `TASKS.md`](#7-changes-that-are-not-in-tasksmd)
8. [Versioning and CHANGELOG](#8-versioning-and-changelog)
9. [Maintenance recipes](#9-maintenance-recipes)

---

## 1. Before you start

| If you are… | Read first |
|---|---|
| An AI agent | [`AGENTS.md`](AGENTS.md). It defines the mandatory reading order. |
| A person | [`README.md`](README.md) → [constitution](.specify/memory/CONSTITUTION.md) → [`SPEC.md`](specs/001-archifact-skill/SPEC.md) → this file |

**Golden rule:** nobody works directly on `main`. Every change, however small, goes in a new branch and enters `main` through a reviewed pull request (PR).

---

## 2. Initial GitHub setup (once)

The repository owner does it, with admin permissions. It is task T001 of [`TASKS.md`](specs/001-archifact-skill/TASKS.md).

### 2.1 Merge options
In **Settings → General → Pull Requests**:
1. Leave only **Allow squash merging** checked. Uncheck "Allow merge commits" and "Allow rebase merging".
2. Check **Automatically delete head branches**.

### 2.2 Protecting `main`
In **Settings → Rules → Rulesets → New branch ruleset**:
1. **Name:** `protect-main`. **Enforcement status:** `Active`.
2. **Target branches:** add `Include default branch`.
3. Turn on these rules:
   - **Restrict deletions**
   - **Block force pushes**
   - **Require a pull request before merging**, with "Required approvals" set to `0` if the team has one person, or to `1` if it has more.
   - **Require status checks to pass**, with the `validate` check. This rule is turned on in task T016, once continuous integration exists.
4. Click **Create**.

> With a single person, GitHub does not let you approve your own PRs. That is why the review consists of reading the changes and doing the merge yourself (see [§6](#6-review-and-merge)).

---

## 3. Change types

| Type | When | Branch example |
|---|---|---|
| `feat` | Adds behavior or content to the skill (cards, workflow) | `feat/T024-deployment-cards` |
| `fix` | Fixes an error | `fix/issue-12-wrong-django-folders` |
| `docs` | Changes documentation only (`specs/`, `docs/`, root files) | `docs/T002-license` |
| `test` | Adds or changes test cases or tests | `test/T029-us1-eval-cases` |
| `ci` | Changes continuous integration (`.github/workflows/`) | `ci/T015-validate-workflow` |
| `chore` | Configuration and maintenance with no functional change | `chore/T007-pyproject` |

---

## 4. Branch workflow

One branch per change. One task of `TASKS.md` is one change.

```mermaid
gitGraph
    commit id: "updated main"
    branch docs/T002-license
    checkout docs/T002-license
    commit id: "docs(T002): create LICENSE"
    checkout main
    merge docs/T002-license id: "squash merge PR #3"
    branch docs/T003-changelog
    checkout docs/T003-changelog
    commit id: "docs(T003): create CHANGELOG"
    checkout main
    merge docs/T003-changelog id: "squash merge PR #4"
```

### Step 1 · Update `main`

```bash
git checkout main
```

```bash
git pull origin main
```

### Step 2 · Create the branch

```bash
git checkout -b <type>/<id>-<description>
```

Example: `git checkout -b docs/T002-license`. The format is in [§5](#5-names-of-branches-commits-and-pull-requests).

### Step 3 · Make the change
- Change **only** the files that the task asks for.
- Mark the task as `[X]` in `TASKS.md`.
- Add a line in `CHANGELOG.md`, section `[Unreleased]`.

### Step 4 · Check locally
Run the checks that already exist (see [`QUICKSTART.md` §3](specs/001-archifact-skill/QUICKSTART.md#3-validate-the-repository-after-t014)). All of them must finish without errors.

### Step 5 · Commit and push

Add only the files of the task, one by one. You **MUST NOT** use `git add .` or `git add -A`: the repository has no `.gitignore` and you would upload generated files.

```bash
git add <files>
```

```bash
git commit -m "<type>(<id>): <imperative description>"
```

```bash
git push -u origin <type>/<id>-<description>
```

### Step 6 · Open the pull request
1. Base: `main`. Compare: your branch.
2. Title: the same as the commit message. Example: `docs(T002): create LICENSE`.
3. Description: fill in the template [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md).

### Step 7 · Wait for the review
- If the person asks for changes, make new commits **in the same branch** and push them with `git push`.
- Do not start another task while this PR is open.

### Step 8 · Merge (a person does it)
The person clicks **Squash and merge**. GitHub deletes the branch automatically.
Go back to step 1 for the next change.

---

## 5. Names of branches, commits and pull requests

The [Conventional Commits](https://www.conventionalcommits.org) standard is used.

| Element | Format | Example |
|---|---|---|
| Branch | `<type>/<id>-<description>` | `feat/T023-pilot-cards` |
| Commit | `<type>(<id>): <imperative description>` | `feat(T023): create the pilot cards` |
| PR title | The same as the main commit | `feat(T023): create the pilot cards` |

| Field | Values |
|---|---|
| `<type>` | `feat`, `fix`, `docs`, `test`, `ci`, `chore` ([§3](#3-change-types)) |
| `<id>` | Task (`T023`), issue (`issue-12`) or specification change (`spec`) |
| `<description>` in the branch | Lowercase with hyphens, 5 words at most |

---

## 6. Review and merge

### 6.1 What is checked in each PR

| Check | Who | Since |
|---|---|---|
| Continuous integration (`validate`): validator, `ruff` and `pytest` | GitHub, automatic | T015 |
| The PR only touches the files of the task | Person | Always |
| The contract cited by the task is met | Person | Always |
| The definition of done is complete (template checkboxes) | Person | Always |
| In 🛑 tasks: the content is correct | Person | Always |

### 6.2 Rules
1. **Only a person merges.** An AI agent **MUST NOT** merge or approve PRs.
2. A PR with red continuous integration **MUST NOT** be merged.
3. The merge is always **Squash and merge**: each PR becomes a single commit in `main`.
4. A task is **done** when its PR is merged, not before.

---

## 7. Changes that are not in `TASKS.md`

They follow the same branch workflow. Classify them first:

| Situation | What to do first | Branch type |
|---|---|---|
| Changes what the skill does | Update `SPEC.md`, `PLAN.md` and `TASKS.md` in their own PR (principle VIII) | `docs/spec-<description>` |
| Fixes an error | Open an issue and create a test case that reproduces it ([§9.3](#93-fix-a-wrong-recommendation)) | `fix/issue-<n>-<description>` |
| Only improves the documentation | Nothing | `docs/<description>` |
| Large new feature (MCP, mobile…) | Create `specs/<NNN>-<name>/` with its own specification | `docs/spec-<NNN>-<name>` |

---

## 8. Versioning and CHANGELOG

- **CHANGELOG format:** [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Each PR adds its line in `[Unreleased]`.
- **Versions:** [SemVer](https://semver.org).

| Bump | When | Example |
|---|---|---|
| MAJOR | The skill workflow or the report format changes | A new section in the report |
| MINOR | A card is added | `dotnet` card |
| PATCH | An existing card is fixed or updated | New Django version in `DJANGO.md` |

To publish a version: a `chore/release-<version>` PR that moves `[Unreleased]` to `[<version>]`. After the merge, the person creates the `v<version>` tag and the GitHub release.

---

## 9. Maintenance recipes

Each recipe is done in its own branch, following [§4](#4-branch-workflow).
The age limits of each card type are in [`DATA-MODEL.md` §4](specs/001-archifact-skill/DATA-MODEL.md#4-cards).

### 9.1 Add a stack
1. Create the branch `feat/add-stack-<id>`.
2. Copy `skills/archifact/references/stacks/_TEMPLATE.md` to `stacks/<ID>.md`.
3. Fill it in using the official documentation and cite it in `sources`.
4. Add its line in `stacks/_INDEX.md`.
5. Create 1 test case that uses it (format in [`contracts/EVAL-CASE.md`](specs/001-archifact-skill/contracts/EVAL-CASE.md)).
6. Run the evals and check that the pass rate does not drop.
7. Add the line to the CHANGELOG and open the PR.

### 9.2 Add an architecture
1. Create the branch `feat/add-architecture-<id>`.
2. Copy `architectures/_TEMPLATE.md` to `architectures/<layer>/<ID>.md` and fill it in.
3. Add it to `architectures/_INDEX.md`.
4. Add its column in the matrix of `references/workflow/2-DECISION.md`.
5. Create 1 test case in which it must win.
6. Run all the evals and check that there are no regressions.
7. Add the line to the CHANGELOG and open the PR.

### 9.3 Fix a wrong recommendation
1. Open an issue with the `wrong-recommendation` template.
2. Create the branch `fix/issue-<n>-<description>`.
3. Create a test case that reproduces the error and check that it fails.
4. Fix the card or the matrix.
5. Run the evals until the case passes without breaking others.
6. Add the line to the CHANGELOG and open the PR. Link the issue in the description.

### 9.4 Update outdated cards
1. Run `python tools/check_freshness.py`, or open the monthly issue that GitHub creates.
2. Create the branch `fix/refresh-<id>` (one per card, or one per card type).
3. Review the card against the official documentation and update `last_reviewed`.
4. Add the line to the CHANGELOG and open the PR.

### 9.5 Run the evals
See [`QUICKSTART.md` §5](specs/001-archifact-skill/QUICKSTART.md#5-run-the-evals-after-t029).
