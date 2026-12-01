# Research: Archifact skill

Decisions taken during planning and source material for the cards.
Each decision follows the format: **Decision**, **Reason** and **Discarded alternatives**.

## Contents
1. [Decisions](#1-decisions)
2. [Architecture catalog](#2-architecture-catalog)
3. [Stack catalog](#3-stack-catalog)
4. [Standards used](#4-standards-used)

---

## 1. Decisions

### R-01 · Documentation structure
- **Decision:** Spec-Driven Development with the GitHub Spec Kit structure (`.specify/memory/CONSTITUTION.md` and `specs/<NNN>-<name>/`), plus `AGENTS.md` at the root.
- **Reason:** they are the most used open standards for projects developed with AI agents. Any person or agent who knows them knows where everything is.
- **Discarded alternatives:** documents with a custom structure, which nobody knows in advance; Kiro specs (`requirements.md`, `design.md`, `tasks.md`), tied to a specific tool.

### R-02 · Instructions for agents
- **Decision:** `AGENTS.md` is the single source. `CLAUDE.md` only contains `@AGENTS.md` and notes specific to Claude Code.
- **Reason:** `AGENTS.md` is the standard across agents (Codex, Cursor and Gemini CLI, among others). The `@` import guarantees that Claude Code reads it in any version.
- **Discarded alternatives:** only `CLAUDE.md`, which leaves out other agents; duplicating the content in both files, which breaks principle XII.

### R-03 · The skill first, the MCP later
- **Decision:** specification 001 is the skill and runs on any Agent Skills host. The MCP will be specification 002 and will serve any MCP client.
- **Reason:** the skill is built and validated sooner. The MCP will reuse the cards and the matrix.
- **Discarded alternatives:** starting with the MCP, which requires code and maintenance from day one. Starting as a Claude-only skill, which leaves out other hosts.

### R-04 · Knowledge format
- **Decision:** Markdown with YAML frontmatter.
- **Reason:** it is easy to read and edit by hand, and the frontmatter can be read from code.
- **Discarded alternatives:** plain YAML, hard to read in long texts; JSON, without comments and hard to read.

### R-05 · Skill structure
- **Decision:** the open [Agent Skills](https://agentskills.io) standard: `SKILL.md` plus `references/`, `assets/` and `scripts/`.
- **Reason:** the skill works in any compatible client and is loaded on demand.
- **Discarded alternatives:** a single large `SKILL.md`, which spends context on every run.

### R-06 · Decision method
- **Decision:** weighted scoring with an explicit matrix (see [`PLAN.md` §4.2](PLAN.md#42-decision-algorithm)).
- **Reason:** the result can be checked by hand and, in specification 002, turned into code.
- **Discarded alternatives:** leaving the decision to the model's free judgment, which is not reproducible; a decision tree, which does not handle trade-offs well.

### R-07 · Testing tools
- **Decision:** evals in folders with the `claude plugin eval` format, run with the `skill-creator` skill; `pytest` for the Python tools.
- **Reason:** it is the official format for skills and it compares results with and without the skill.
- **Discarded alternatives:** the old `evals/evals.json` format, which is no longer used for new cases.

### R-08 · Python tools
- **Decision:** Python 3.12, `PyYAML`, `pytest` and `ruff`.
- **Reason:** they are standard, they have few dependencies and `ruff` covers linting and formatting in a single tool.
- **Discarded alternatives:** Node.js, which adds a second ecosystem; `flake8` + `black` + `isort`, which are 3 tools instead of 1.

### R-09 · License
- **Decision:** MIT.
- **Reason:** the simplest and most permissive.
- **Discarded alternatives:** Apache-2.0, longer and with no advantage for this project.

### R-10 · Language
- **Decision:** the whole repository in English: documentation, cards, code, comments and commit messages. Applied in task T004. The skill still answers in the user's language (FR-019).
- **Reason:** decision of the project owner. English is the standard language of open source and of AI tools, so any developer can contribute.
- **Discarded alternatives:** content in Spanish with code in English (previous decision, replaced on 2026-11-25).

### R-11 · Git workflow
- **Decision:** GitHub Flow: one branch per change from `main`, pull request, continuous integration, human review and "Squash and merge". Messages follow Conventional Commits.
- **Reason:** it is the simplest and best-known workflow. Each task becomes a single reviewed commit in `main`, and the history reads as a list of tasks.
- **Discarded alternatives:** Git Flow (`develop` and `release` branches), too complex for a single product; working directly on `main`, which does not allow a review before integrating.

### R-12 · Uppercase Markdown file names
- **Decision:** all `.md` files have an uppercase name (`SPEC.md`, `PLAN.md`, `FASTAPI.md`). Folders and non-Markdown files stay lowercase.
- **Reason:** decision of the project owner. It separates the documentation from the other files at a glance.
- **Consequences:**
  - The automatic Spec Kit commands (`/speckit.*`) look for `spec.md`, `plan.md` and `tasks.md` in lowercase. They are not used: the Spec Kit structure is followed by hand.
  - The test case files (`prompt.md` and graders) keep their lowercase names because `claude plugin eval` requires them.
  - On macOS and Windows, which do not tell uppercase from lowercase in file names, a case-only rename is done with `git mv`.
- **Discarded alternatives:** lowercase, as in Spec Kit; uppercase also in the test cases, which would break the eval tool.

### R-13 · No `.gitignore` in the repository
- **Decision:** the repository does not include a `.gitignore`. Each local copy excludes the generated files in `.git/info/exclude` ([`QUICKSTART.md` §2](QUICKSTART.md#2-set-up-the-environment-after-t008)).
- **Reason:** decision of the project owner.
- **Consequences:**
  - `git add .` and `git add -A` are forbidden: each commit adds only the files of its task.
  - If someone uploads a generated file (`skills/archifact-workspace/`, `__pycache__/`), the PR review detects it and it is removed in the same branch.
- **Discarded alternatives:** a versioned `.gitignore`, which is the common practice.

### R-14 · D04 is a stack preference, not a score
- **Decision:** D04 ("Known stack") is not scored. The matrix and the score use the other 13 drivers. D04 only decides the stack, with the rules of [`PLAN.md` §4.3](PLAN.md#43-stack-choice).
- **Reason:** decision of the project owner, chosen for human control. The stack that the team knows stays visible and is never traded off against other drivers inside a sum. A conflict with the requirements is reported, and the person decides.
- **Discarded alternatives:** giving D04 fixed values (for example "knows the suggested stack: yes / no") and scoring it, which hides the decision inside the numbers and reduces the team's knowledge to 2 values.

---

## 2. Architecture catalog

Source material for the 20 cards. Complexity goes from 1 (very low) to 5 (very high).

| `id` | Layer | What it is | Complexity |
|---|---|---|---|
| `layered-monolith` | deployment | A single application split into technical layers | 1 |
| `modular-monolith` | deployment | A single application split into isolated business modules | 2 |
| `microservices` | deployment | Small services that are deployed separately | 5 |
| `serverless` | deployment | Functions that the cloud provider runs on demand | 3 |
| `event-driven` | deployment | Components that communicate by publishing events | 4 |
| `microkernel` | deployment | A minimal core that is extended with plugins | 3 |
| `pipes-and-filters` | deployment | A chain of steps that transform data | 2 |
| `layered` | code | Presentation, business and data in separate layers | 1 |
| `hexagonal` | code | The business at the center; the infrastructure connects through ports and adapters | 3 |
| `clean-onion` | code | Concentric layers with dependencies pointing to the center | 3 |
| `ddd` | code | A business model split into contexts, each with its own language | 4 |
| `vertical-slice` | code | Code grouped by feature, not by technical layer | 2 |
| `cqrs` | code | Separate models for reading and for writing | 4 |
| `event-sourcing` | code | The state is stored as a list of events | 5 |
| `mvc-mvvm-family` | code | Separation between the interface and its logic (MVC, MVP, MVVM) | 1 |
| `rendering-strategies` | frontend | Where and when the HTML is generated: SPA, SSR, SSG, ISR, RSC, islands | 2 |
| `feature-sliced-design` | frontend | Frontend code organized by layers and features | 2 |
| `state-management` | frontend | Separation between server state and client state | 2 |
| `micro-frontends` | frontend | A frontend split into parts that different teams deploy | 5 |
| `bff` | frontend | A dedicated backend for each client type | 3 |

---

## 3. Stack catalog

| `id` | Default idiomatic architecture | Tool to enforce the boundaries |
|---|---|---|
| `react` | `feature-sliced-design` | eslint-plugin-boundaries, dependency-cruiser |
| `nextjs` | `rendering-strategies` + `bff` | dependency-cruiser |
| `angular` | standalone components per feature | Nx module boundaries |
| `vue-nuxt` | `feature-sliced-design` with Pinia | eslint-plugin-boundaries |
| `django` | `layered` with apps as modules | import-linter |
| `fastapi` | `hexagonal` | import-linter |
| `spring-boot` | `hexagonal` or `modular-monolith` (Spring Modulith) | ArchUnit |
| `nestjs` | modules with `ddd` | dependency-cruiser |

---

## 4. Standards used

| Standard | Purpose | Reference |
|---|---|---|
| Spec Kit (Spec-Driven Development) | Structure of the specification, plan and tasks | https://github.com/github/spec-kit |
| AGENTS.md | Instructions for AI agents | https://agents.md |
| Agent Skills | Skill structure | https://agentskills.io |
| Keep a Changelog | CHANGELOG format | https://keepachangelog.com |
| Semantic Versioning | Version numbers | https://semver.org |
| Contributor Covenant | Code of conduct | https://www.contributor-covenant.org |
| C4 model | Architecture diagrams in the report | https://c4model.com |
| MADR | ADR template in the report | https://adr.github.io/madr |
