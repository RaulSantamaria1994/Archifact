# AGENTS.md

Instructions for AI agents ([agents.md](https://agents.md) standard). Follow this file **always the same way**, whatever context you have.
Project: Archifact, a skill that recommends software architectures. It is developed with Spec-Driven Development ([Spec Kit](https://github.com/github/spec-kit)).

## 1. Reading order at the start of every session

Read these files **in this order**, in full, at the start of every session. Do it also if the conversation was summarized or if you think you remember them.

| # | File | Purpose |
|---|---|---|
| 1 | `AGENTS.md` | This protocol |
| 2 | `.specify/memory/CONSTITUTION.md` | Non-negotiable rules |
| 3 | `CONTRIBUTING.md` | Branch, commit and pull request workflow |
| 4 | `specs/001-archifact-skill/TASKS.md` | Work status and next task |

**Source of truth for the status:** the `main` branch on GitHub and the open pull requests. You **MUST NOT** rely on the conversation memory or on a summary.

## 2. What to do now (follow the first case that applies)

1. **There is an ambiguity, a contradiction or missing information** → stop and ask the person.
2. **One of your PRs is open** → read its comments, apply the changes in that same branch and wait for the merge. Do not start another task.
3. **The person asks for something that is not in `TASKS.md`** → classify it with `CONTRIBUTING.md` §7 and follow that path.
4. **In any other case** → update `main` and take the first `[ ]` task of `TASKS.md`, from top to bottom, whose previous phases are complete.

## 3. What to read for each task

After step 1, read **only** what the task needs:

| If the task… | Also read |
|---|---|
| Cites a contract (`contracts/…`) | That contract |
| Cites a section (`PLAN.md §4.2`, `DATA-MODEL.md §1`…) | That section |
| Creates or changes a card | Its contract, its template `_TEMPLATE.md` and the pilot card of the same type |
| Creates test cases | `contracts/EVAL-CASE.md` and the scenarios in `SPEC.md` |
| Changes Python code | Constitution §6 and the existing tests |
| Changes the specification | `SPEC.md`, `PLAN.md` and `checklists/REQUIREMENTS.md` |
| Uses a term you do not know | `docs/GLOSSARY.md` |

Read `RESEARCH.md` only if the task asks for the reason behind a decision.

## 4. Workflow for each task

The details, with commands, are in `CONTRIBUTING.md` §4.

1. Update `main` and create the branch `<type>/<id>-<description>`.
2. Change **only** the files that the task names.
3. Mark the task `[X]` in `TASKS.md` and add its line to `CHANGELOG.md`.
4. Run the local checks (§5).
5. Commit with `<type>(<id>): <description>` and push the branch.
6. Open the PR against `main` with the template. In 🛑 tasks, explain what the person must approve.
7. Stop. Wait for the person to review and merge.

## 5. Commands

```bash
pip install -r tools/requirements.txt
```

```bash
python tools/validate_references.py
```

```bash
ruff check . && ruff format --check .
```

```bash
pytest
```

Run only the ones that already exist.

## 6. Forbidden

- Committing or pushing directly to `main`.
- Merging or approving a pull request.
- Working on more than one task at a time.
- Changing files that the task does not name.
- Using `git add .` or `git add -A`, or adding a `.gitignore`. Run `git add` only on the files of the task.
- Writing versions or libraries from memory: check the official documentation.
- Skipping a 🛑 checkpoint.
- Creating a `.md` file with a lowercase name, except for the exceptions in constitution §5.1.
