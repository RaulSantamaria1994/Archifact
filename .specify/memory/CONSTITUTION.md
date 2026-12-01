# Archifact Constitution

Non-negotiable rules of the project. Every specification, plan, task and line of code **MUST** follow them.
If a document contradicts this constitution, the constitution wins.

## Contents
1. [Normative words](#1-normative-words)
2. [Product principles](#2-product-principles)
3. [Engineering principles](#3-engineering-principles)
4. [Writing rules](#4-writing-rules)
5. [Naming and format rules](#5-naming-and-format-rules)
6. [Python code rules](#6-python-code-rules)
7. [Measurable limits](#7-measurable-limits)
8. [Development workflow](#8-development-workflow)
9. [Governance](#9-governance)

---

## 1. Normative words

| Word | Meaning |
|---|---|
| **MUST** | Mandatory. Not doing it is an error. |
| **MUST NOT** | Forbidden. Doing it is an error. |
| **MAY** | Optional. It is decided case by case. |

---

## 2. Product principles

They define how the skill behaves. If two principles clash, the one with the lower number wins.

### I. The user's constraints rule
What the user imposes (technology, architecture, provider, budget) is always respected.
If it clashes with their requirements, the skill keeps it and explains the risk in the report.

### II. The simplest thing that works
If two architectures tie (score difference ≤ 10 %), the one with the lower complexity wins.
The skill recommends the structure with the fewest layers and folders that meets the requirements.

### III. No hidden assumptions
Every value that the skill does not know for certain appears in the "Assumptions" section of the report.

### IV. Explicit trade-offs
Each recommendation states what is gained, what is lost and which alternatives were discarded.

### V. Understandable by a junior
The report defines every technical term it uses.
The folder structures it proposes can be explained in 5 sentences or fewer.

### VI. Dated and sourced knowledge
Each card has a review date (`last_reviewed`) and at least 1 source (`sources`).
If a card exceeds its age limit, the report warns about it.

### VII. Think about evolution
The report states which measurable signals will indicate that the architecture must change, and into which one.

---

## 3. Engineering principles

They define how the project is built.

### VIII. Specification first
Every behavior change starts in `specs/<NNN>-<name>/SPEC.md`.
The order is always: specification → plan → tasks → implementation.

### IX. Evals first
- The test cases of a user story are written and approved **before** implementing it.
- The tests of a Python tool are written **before** its code and must fail at first.

### X. Explicit language
All documentation follows the [writing rules](#4-writing-rules).
An instruction that allows two interpretations is an error.

### XI. Measurable optimization
- **Skill context:** one run reads at most 10 files from `references/`.
- **Cost:** the average number of tokens per run does not grow more than 15 % between versions, unless the CHANGELOG justifies it.
- **Code:** do not optimize without measuring. If an optimization reduces readability, readability wins.

### XII. Single source of truth
Each piece of data lives in a single file. The other files link to it.

### XIII. AI execution with human control
- The AI runs the tasks of `TASKS.md` in order, one at a time.
- The AI reads the documents in the fixed order of `AGENTS.md` §1 at the start of each session, without relying on the conversation memory.
- If something is ambiguous, contradictory or missing, the AI **MUST** stop and ask. It **MUST NOT** guess.
- At each checkpoint marked with 🛑, the AI **MUST** stop until a person approves.

### XIV. Every change goes through a pull request
- Every change is made in a new branch created from an updated `main`.
- Every change enters `main` through a pull request with green continuous integration.
- Only a person merges, always with "Squash and merge". The AI **MUST NOT** merge, approve PRs or push to `main`.
- The procedure is in [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

---

## 4. Writing rules

They apply to the documentation, the cards, `SKILL.md` and the report that the skill generates.

1. Write sentences of 25 words at most, with one idea per sentence.
2. Use the imperative in instructions: "Read", "Create", "Check".
3. Use concrete numbers. Write "3 people", not "a few people".
4. You **MUST NOT** use vague words: "maybe", "perhaps", "might", "etc.", "some", "usually", "normally", "sometimes", "and so on".
5. Define each technical term the first time it appears in a file, with a link to [`docs/GLOSSARY.md`](../../docs/GLOSSARY.md) or with a short definition in brackets.
6. Prefer lists and tables to paragraphs.
7. Give a concrete example for each rule that is not obvious.
8. Each file covers a single topic.

**Example**
- ❌ "Microservices are usually a good idea when the team is large."
- ✅ "Use microservices if the team has more than 30 people and at least 2 parts of the system have different loads."

---

## 5. Naming and format rules

### 5.1 Names
| Element | Rule | Example |
|---|---|---|
| Markdown files | Name in English and in **UPPERCASE**, with hyphens; `.md` extension in lowercase | `DATA-MODEL.md` |
| Markdown files with a standard name | The name set by their standard, also in uppercase | `README.md`, `CODE_OF_CONDUCT.md`, `PULL_REQUEST_TEMPLATE.md` |
| Other files | English, lowercase and hyphens (kebab-case). Python files use underscores, because Python does not allow hyphens in module names. | `trigger-queries.json`, `validate_references.py` |
| Folders | English, lowercase and hyphens (kebab-case) | `references/stacks/` |
| Cards | The file name is the `id` field in uppercase. The `id` is lowercase. | `id: fastapi` → `FASTAPI.md` |
| Files read in order | Numeric prefix | `1-INTERVIEW.md` |
| Templates and indexes | `_` prefix | `_TEMPLATE.md`, `_INDEX.md` |
| Specifications | `specs/<NNN>-<name>/` with 3 digits | `specs/001-archifact-skill/` |

**Exception to uppercase:** the files of a test case (`evals/<case>/prompt.md` and `evals/<case>/graders/*.md`). Their names are set by the `claude plugin eval` format, and changing them would break the tool.

### 5.2 Language
- All repository content is in **English**: documentation, cards, code identifiers, comments, docstrings, commit messages and pull requests.
- File names are in English.
- The skill answers in the user's language (FR-019).
- **Exception:** test data that checks FR-019 (answering in the user's language) MAY be in another language.

### 5.3 Markdown
1. A single `#` title per file, and headings in order, without skipping levels.
2. Files longer than 100 lines have a table of contents at the beginning.
3. Code blocks state the language.
4. Internal links are relative.
5. Tables have at most 6 columns. Exception: the tables of the decision matrix have 1 column per architecture of the layer (`DATA-MODEL.md` §5.1).

---

## 6. Python code rules

They apply to `tools/` and to `skills/archifact/scripts/`.

1. Python 3.12. The only runtime dependency is `PyYAML`; the development ones are `pytest` and `ruff`. Adding another dependency requires updating this constitution.
2. Names are descriptive and in English: `count_lines`, not `cl`.
3. Each function does a single thing and has 30 lines at most.
4. All functions have *type hints* (types on parameters and return value) and a docstring in English that states what the function does, what it receives and what it returns.
5. Comments explain **why**, not **what**.
6. You **MUST NOT** use: nested comprehensions, lambdas with more than one expression, metaprogramming, `global` or `*` imports.
7. Use functions. Use a `dataclass` only when there is state to keep.
8. Error messages state: the file, the line if known, what fails and how to fix it.
   - Example: `stacks/FASTAPI.md: missing field 'last_reviewed'. Add it with the format YYYY-MM-DD.`
9. Read files with `pathlib` and `encoding="utf-8"`. Go through each file only once.
10. `ruff check` and `ruff format --check` finish without warnings. Each public function has at least one test in `pytest`.

**Style example**

```python
from pathlib import Path


def count_lines(file_path: Path) -> int:
    """Count the lines of a text file.

    Args:
        file_path: Path of the file to count.

    Returns:
        Number of lines in the file.
    """
    text = file_path.read_text(encoding="utf-8")
    return len(text.splitlines())
```

---

## 7. Measurable limits

| Element | Maximum | Who checks it |
|---|---|---|
| `SKILL.md` | 250 lines | Validator |
| `references/workflow/*.md` | 200 lines | Validator |
| Architecture card | 120 lines | Validator |
| Stack card | 200 lines | Validator |
| Technology card | 150 lines | Validator |
| `_INDEX.md` | 60 lines | Validator |
| `AGENTS.md` | 100 lines | Validator |
| Python file | 300 lines | Validator |
| Python function | 30 lines | Task review |
| Generated report | 300 lines | Common eval grader |
| Files from `references/` read in one run | 10 | Common eval grader |

"Validator" is `tools/validate_references.py`.

---

## 8. Development workflow

### 8.1 Spec-Driven Development (SDD)
1. **Specify:** `SPEC.md` states **what** and **why**, without technical details.
2. **Plan:** `PLAN.md`, `RESEARCH.md`, `DATA-MODEL.md`, `contracts/` and `QUICKSTART.md` state **how**.
3. **Break down:** `TASKS.md` lists the tasks in order.
4. **Implement:** the tasks are run one by one.

### 8.2 Git
The full procedure is in [`CONTRIBUTING.md`](../../CONTRIBUTING.md). Summary:

| Element | Rule | Example |
|---|---|---|
| Branch | One per change (one task = one change), created from `main` | `docs/T002-license` |
| Commit | Conventional Commits: `<type>(<id>): <imperative description>` | `docs(T002): create LICENSE` |
| Pull request | One per branch, with the same title as the commit | — |
| Merge | Squash and merge, done only by a person | — |
| CHANGELOG | Each PR adds its line in `[Unreleased]` | — |
| Versions | SemVer (see `CONTRIBUTING.md` §8) | `1.2.0` |

### 8.3 Definition of done (all tasks)
- [ ] The task and its contract in `contracts/` are met.
- [ ] The validator, `ruff` and `pytest` finish without errors (once they exist).
- [ ] The CHANGELOG has the line of the task.
- [ ] The task is marked `[X]` in `TASKS.md`.
- [ ] The PR is open with the complete template and green continuous integration.
- [ ] A person has merged it. **Until the merge, the task is not done.**

---

## 9. Governance

1. This constitution ranks above any other document in the repository.
2. Changing it requires a pull request that explains the reason and updates the affected documents.
3. Constitution versioning: MAJOR = a principle is removed or redefined; MINOR = a principle or a rule is added; PATCH = clarifications.

**Version:** 1.3.1 · **Ratified:** 2026-11-25 · **Last amended:** 2026-12-01

| Version | Change |
|---|---|
| 1.3.1 | The tables of the decision matrix are exempt from the 6-column limit (§5.3) |
| 1.3.0 | All repository content in English, with an exception for FR-019 test data (§5.2) |
| 1.2.0 | Markdown file names in uppercase (§5.1) |
| 1.1.0 | Principle XIV (branch and pull request workflow) and fixed reading order in principle XIII |
| 1.0.0 | Initial version |
