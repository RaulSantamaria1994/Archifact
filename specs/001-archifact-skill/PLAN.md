# Implementation plan: Archifact skill

**Branch:** `001-archifact-skill` · **Date:** 2026-11-25 · **Specification:** [`SPEC.md`](SPEC.md)

This document states **how** to build what [`SPEC.md`](SPEC.md) asks for.

## Contents
1. [Summary](#1-summary)
2. [Technical context](#2-technical-context)
3. [Constitution check](#3-constitution-check)
4. [Skill design](#4-skill-design)
5. [Project structure](#5-project-structure)
6. [Complexity tracking](#6-complexity-tracking)
7. [Maintenance and workflow](#7-maintenance-and-workflow)

---

## 1. Summary

Archifact is a skill that follows the open [Agent Skills](https://agentskills.io) standard: a `SKILL.md` file and support files in `references/` and `assets/`.
`SKILL.md` contains the workflow. The knowledge is in Markdown cards that the skill reads only when it needs them.
Two Python tools validate the cards and detect the outdated ones. Quality is measured with test cases (evals).

---

## 2. Technical context

| Field | Value |
|---|---|
| **Project type** | Agent Skills skill with maintenance tools |
| **Skill language** | Markdown with YAML frontmatter |
| **Tools language** | Python 3.12 |
| **Dependencies** | `PyYAML` (runtime); `pytest` and `ruff` (development) |
| **Storage** | Files in the repository; no database |
| **Testing** | Evals in the `claude plugin eval` folder format; `pytest` for the tools. Trigger tests are host-agnostic. |
| **Platform** | Any host that loads Agent Skills: Cursor, Claude Code, GitHub Copilot, Gemini CLI |
| **Performance** | ≤ 10 files from `references/` per run; tokens ≤ +15 % between versions |
| **Constraints** | Line limits of [constitution §7](../../.specify/memory/CONSTITUTION.md#7-measurable-limits) |
| **Scope** | 20 architecture cards, 8 stack cards, 7 technology cards and ≥ 25 test cases |

---

## 3. Constitution check

| Principle | How this plan meets it | Status |
|---|---|---|
| I. Constraints rule | Hard filter and imposed-architecture rule (§4.2, steps 1 and 6) | ✅ |
| II. The simplest thing | Tie-break by complexity (§4.2, step 5) | ✅ |
| III. No hidden assumptions | "Assumptions" section in the report ([contract](contracts/REPORT.md)) | ✅ |
| IV. Trade-offs | "Scores" and "Alternatives" sections in the report | ✅ |
| V. Junior | "Terms used" section in the report; common grader | ✅ |
| VI. Dated knowledge | Mandatory `last_reviewed` and `sources`; `check_freshness.py` | ✅ |
| VII. Evolution | "Evolution" section in the report; `evolves_to` field | ✅ |
| VIII. Specification first | This plan comes from `SPEC.md` | ✅ |
| IX. Evals first | In `TASKS.md`, the cases of each story come before its implementation | ✅ |
| X. Explicit language | Writing rules and graders without vague words | ✅ |
| XI. Measurable optimization | On-demand reading (§4.1) and line limits | ✅ |
| XII. Single source | Formats in `contracts/`, entities in `DATA-MODEL.md` | ✅ |
| XIII. AI with human control | 🛑 checkpoints in `TASKS.md` and fixed reading order in `AGENTS.md` | ✅ |
| XIV. Every change through a PR | One branch and one PR per task; continuous integration from T015 | ✅ |

---

## 4. Skill design

### 4.1 Workflow

| Step | Action | File it reads | Result |
|---|---|---|---|
| 1 | Interview | `references/workflow/1-INTERVIEW.md` | Answers or assumptions |
| 2 | Build the profile | (the same) | [Project profile](DATA-MODEL.md#3-project-profile) |
| 3 | Apply filters and score | `references/workflow/2-DECISION.md` | Ranking per layer |
| 4 | Read the winning cards | `references/architectures/<layer>/<ID>.md` (1–3 cards) | Architecture details |
| 5 | Adapt to the stack | `references/stacks/<ID>.md` (1) and `references/technologies/<ID>.md` (0–2) | Folders, libraries and tools |
| 6 | Write the report | `references/workflow/3-REPORT.md` | [Report](contracts/REPORT.md) |

**Maximum total of files read:** 3 + 3 + 1 + 2 + 1 (stacks `_INDEX.md`) = **10**.

### 4.2 Decision algorithm

It is applied to each layer: deployment, code and frontend (the last one only if D01 includes web).

1. **Hard filter.** Discard every architecture that breaks a constraint.
2. **Fit.** For each driver, read in the matrix the fit (0–3) of the architecture with the value of the driver.
3. **Weight.** Each driver weighs 1. Critical drivers weigh 2. The drivers that the user marks as priorities weigh 3.
4. **Score.** `score = Σ (weight × fit)` over the 13 scored drivers (all except D04, see §4.3).
5. **Tie-break.** If the difference between the top two is ≤ 10 % of the higher one, the one with the lower complexity wins.
6. **Imposed architecture.** If the user imposes one, it is used. The top-scoring one goes to "Alternatives" and the cost of the imposed one goes to "Risks and warnings".

**Example (deployment layer, 3 drivers for brevity)**

| Driver (value) | Weight | Modular monolith | Microservices |
|---|---|---|---|
| D03 team (1–3) | 2 | 3 → 6 | 0 → 0 |
| D05 scale (< 100) | 2 | 3 → 6 | 1 → 2 |
| D06 deadline (< 3 months) | 2 | 3 → 6 | 0 → 0 |
| **Total** | | **18** | **2** |

The modular monolith wins.

### 4.3 Stack choice

The stack is chosen after the architecture, with these rules in order. The first rule that applies wins.

1. **Imposed stack.** If a constraint imposes a stack, use it and label it `[IMPOSED]`.
2. **Known stack (D04).** If the team knows a stack that covers the product type (D01), use it and label it `[SUGGESTED]`, with the reason "the team knows it". If D04 lists several, use the first one the user wrote. If the stack has no card, FR-011 applies.
3. **No stack.** If D04 is empty, propose a stack and justify it (FR-012).
4. **Conflicts.** If the chosen stack clashes with a driver (example: D10 = yes and a stack without real-time support), keep it and explain the risk in "Risks and warnings". The person decides whether to change it.

**Why D04 is not scored:** the stack that the team knows must not be traded off against other drivers inside a sum. It stays visible and under the person's control ([`RESEARCH.md` R-14](RESEARCH.md#r-14--d04-is-a-stack-preference-not-a-score)).

### 4.4 Components

| Component | Responsibility | Format |
|---|---|---|
| `SKILL.md` | Workflow and reference map | [contract](contracts/SKILL-MD.md) |
| `references/workflow/` | Interview, decision and report | [data model](DATA-MODEL.md) and [report contract](contracts/REPORT.md) |
| `references/architectures/` | 20 cards | [contract](contracts/ARCHITECTURE-CARD.md) |
| `references/stacks/` | 8 cards | [contract](contracts/STACK-CARD.md) |
| `references/technologies/` | 7 cards | [contract](contracts/TECHNOLOGY-CARD.md) |
| `assets/` | ADR and C4 templates | Markdown |
| `evals/` | Test cases | [contract](contracts/EVAL-CASE.md) |
| `tools/validate_references.py` | Applies the validation rules V-01 to V-11 | Python |
| `tools/check_freshness.py` | Lists the outdated cards | Python |

---

## 5. Project structure

### 5.1 Documentation (Spec Kit standard)

```text
.specify/memory/CONSTITUTION.md      Non-negotiable rules
specs/001-archifact-skill/
├── SPEC.md                          What and why
├── PLAN.md                          How (this file)
├── RESEARCH.md                      Decisions and research
├── DATA-MODEL.md                    Entities and validation rules
├── contracts/                       Exact formats of each file
│   ├── SKILL-MD.md
│   ├── REPORT.md
│   ├── ARCHITECTURE-CARD.md
│   ├── STACK-CARD.md
│   ├── TECHNOLOGY-CARD.md
│   └── EVAL-CASE.md
├── QUICKSTART.md                    How to test the feature
├── TASKS.md                         Tasks in order
└── checklists/REQUIREMENTS.md       Specification quality
```

### 5.2 Code and content (repository root)

```text
Archifact/
├── README.md                    Entry point for people
├── AGENTS.md                    Entry point for AI agents (agents.md standard)
├── CLAUDE.md                    Imports AGENTS.md
├── CONTRIBUTING.md              Workflow and maintenance recipes
├── CHANGELOG.md                 Keep a Changelog
├── CODE_OF_CONDUCT.md           Contributor Covenant
├── SECURITY.md                  How to report problems
├── LICENSE                      MIT
├── pyproject.toml               ruff and pytest configuration
├── docs/GLOSSARY.md
├── skills/
│   ├── archifact/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── workflow/        1-INTERVIEW.md, 2-DECISION.md, 3-REPORT.md
│   │   │   ├── architectures/   _INDEX.md, _TEMPLATE.md, deployment/, code/, frontend/
│   │   │   ├── stacks/          _INDEX.md, _TEMPLATE.md, <ID>.md
│   │   │   └── technologies/    _INDEX.md, _TEMPLATE.md, <ID>.md
│   │   ├── assets/              ADR-TEMPLATE.md, C4-MERMAID-TEMPLATE.md
│   │   └── evals/<case>/        prompt.md, case.yaml, graders/
│   └── archifact-workspace/     Eval results (outside git)
├── tests/trigger-queries.json   Trigger queries
├── tools/
│   ├── requirements.txt
│   ├── validate_references.py
│   ├── check_freshness.py
│   └── tests/                   fixtures/, test_*.py
├── .github/
│   ├── workflows/               validate.yml, freshness.yml
│   ├── ISSUE_TEMPLATE/          NEW-STACK.md, KNOWLEDGE-UPDATE.md, WRONG-RECOMMENDATION.md
│   └── PULL_REQUEST_TEMPLATE.md
└── .claude-plugin/              plugin.json, marketplace.json
```

**No `.gitignore`:** the repository does not include a `.gitignore` ([`RESEARCH.md` R-13](RESEARCH.md#r-13--no-gitignore-in-the-repository)). Each local copy excludes the generated files in `.git/info/exclude` ([`QUICKSTART.md` §2](QUICKSTART.md#2-set-up-the-environment-after-t008)).

**`pyproject.toml` configuration:** `requires-python = ">=3.12"`; ruff with line length 100, rules `E`, `F`, `I`, `B`, `UP` and `C90`, and maximum complexity 8; pytest with `testpaths = ["tools/tests"]`.

---

## 6. Complexity tracking

There are no exceptions to the constitution.

| Exception | Why it is needed | Simpler alternative discarded |
|---|---|---|
| — | — | — |

---

## 7. Maintenance and workflow

| Topic | Where it is |
|---|---|
| Branch workflow, pull requests and merge | [`CONTRIBUTING.md` §4–§6](../../CONTRIBUTING.md#4-branch-workflow) |
| Recipes: add a stack or an architecture, fix a recommendation, update cards | [`CONTRIBUTING.md` §9](../../CONTRIBUTING.md#9-maintenance-recipes) |
| Card age limits | [`DATA-MODEL.md` §4](DATA-MODEL.md#4-cards) |
| Versioning | [`CONTRIBUTING.md` §8](../../CONTRIBUTING.md#8-versioning-and-changelog) |

All the evals run in each MINOR or MAJOR version.

### 7.1 Future specifications
| Specification | Contents |
|---|---|
| `002-archifact-mcp` | MCP server with a deterministic decision engine, for any MCP client |
| `003-mobile` | Mobile cards |
| `004-data-ai` | Data and AI cards |
| `005-more-stacks` | .NET, Go, Rails, Laravel, Express and Flask |
| `006-repo-analysis` | Stack detection in existing repositories |
