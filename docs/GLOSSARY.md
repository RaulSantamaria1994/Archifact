# Glossary

Definitions of the project terms, in alphabetical order. Each definition has one or two sentences.
If you need a term that is missing, add it in its position.

| Term | Definition |
|---|---|
| **Acceptance scenario** | A concrete example of behavior in the Given / When / Then format. |
| **ADR** (Architecture Decision Record) | A short document that records a decision: the context, the decision, the alternatives and the consequences. The skill generates one for the user on request. |
| **Agent Skills** | Open standard that defines the structure of a skill: `SKILL.md` plus the `references/`, `assets/` and `scripts/` folders. |
| **AGENTS.md** | Standard file at the root of the repository with the instructions for any AI agent. |
| **Baseline** | A run of a test case **without** the skill. It measures whether the skill improves the result. |
| **Branch** | A parallel copy of the code in git, where a change is made without touching `main`. |
| **C4** | A standard way of drawing architectures by levels. Two are used: context (the system and who uses it) and containers (the parts that are deployed). |
| **Card** | A Markdown file with the knowledge about an architecture, a stack or a technology area. It follows its contract. |
| **CHANGELOG** | The `CHANGELOG.md` file with the list of changes in each version. |
| **Checkpoint 🛑** | A point in `TASKS.md` where the AI stops until a person writes "approved". |
| **CI** (continuous integration) | Automatic checks that GitHub runs on each pull request. |
| **Commit** | A set of changes saved in git, with a message that describes it. |
| **Complexity (1–5)** | Difficulty of an architecture: 1 = very low, 2 = low, 3 = medium, 4 = high, 5 = very high. |
| **Constitution** | The `.specify/memory/CONSTITUTION.md` file with the non-negotiable rules of the project. |
| **Constraint** | Something the user imposes and the skill always respects. Example: "use Angular". |
| **Context (context window)** | The text that the AI model has loaded while it works. The less it takes up, the faster and cheaper the run. |
| **Contract** | A file in `contracts/` that defines the exact format of a file type. |
| **Conventional Commits** | Standard for writing commit messages: `<type>(<id>): <description>`. Example: `docs(T002): create LICENSE`. |
| **Driver** | A project characteristic that influences the decision. There are 14, from D01 to D14. Example: team size. |
| **Eval (test case)** | A folder with an example prompt and the description of the correct result. It measures whether the skill answers well. |
| **Fit (0–3)** | How well an architecture fits the value of a driver: 0 = does not fit, 1 = fits with effort, 2 = fits, 3 = ideal fit. |
| **Frontmatter** | A block of YAML data at the start of a Markdown file, between two `---` lines. |
| **Functional requirement (FR)** | Something the system MUST do. Example: FR-001. |
| **Grader** | A file with a checkable statement about the result of a test case. It passes or fails. |
| **Hard filter** | A rule that discards an architecture before scoring it, because it breaks a constraint. |
| **Host** | An agent product that loads skills. Examples: Cursor, Claude Code, GitHub Copilot, Gemini CLI. |
| **Idiomatic** | The natural and recommended way of doing something in a specific framework. |
| **Layer** | Each architecture decision that the skill takes: deployment, code organization and frontend. |
| **Linter** | A program that reviews the code and warns about style or quality errors. The project uses `ruff`. |
| **Markdown** | A text format with simple marks (`#` for titles, `-` for lists). |
| **MCP** (Model Context Protocol) | A protocol that lets an AI assistant use external tools. Specification 002 will serve any MCP client. |
| **Merge** | Integrating the changes of one branch into another. Here it is always done with "Squash and merge" into `main`. |
| **Mermaid** | A text language that turns into diagrams. |
| **Microservices** | An architecture in which the system is split into small services that are deployed separately. |
| **Monolith** | An architecture in which the whole system is deployed as a single application. |
| **MVP** (minimum viable product) | The smallest version that already delivers value. Here it is user story 1. |
| **Overengineering** | Recommending a solution that is more complex than the project needs. |
| **Plugin** | A host-specific package that installs one or more skills. Claude Code uses `.claude-plugin/`. |
| **Prompt** | The text that is sent to the AI model. |
| **Pull request (PR)** | A proposal of changes on GitHub, to review them before joining them to the main branch. |
| **pytest** | A Python tool to run tests. |
| **Reference** | A file in `skills/archifact/references/`. The skill reads it only when it needs it. |
| **Report** | The final answer of the skill. Its format is in `contracts/REPORT.md`. |
| **Ruleset** | A set of GitHub rules that protects a branch. Example: blocking direct pushes to `main`. |
| **SDD** (Spec-Driven Development) | A way of working in which the specification is written first, then the plan, then the tasks and finally the code. |
| **SemVer** | Version format `MAJOR.MINOR.PATCH`, for example `1.2.0`. |
| **Skill** | A folder with instructions (`SKILL.md`) and support files that an agent loads when the task needs it. |
| **Software architecture** | The way a system is organized: which parts it is split into, what each part does and how they communicate. |
| **Spec Kit** | GitHub tool and structure for Spec-Driven Development: `constitution`, `spec`, `plan`, `tasks`. |
| **Squash and merge** | A type of merge that joins all the commits of a PR into a single commit in `main`. |
| **Stack** | The language and framework used to build the project. Example: Python + Django. |
| **Success criterion (SC)** | A measurable result that shows whether the product meets its goal. Example: SC-001. |
| **Task `[P]`** | A task that can be done in parallel with other `[P]` tasks of the same phase. |
| **Token** | The unit of text that the model processes (about 3/4 of a word). It measures the cost of each run. |
| **Trade-off** | What is gained and what is lost when choosing an option. |
| **Trigger** | When an agent decides to use the skill based on what the user writes. It depends on the `description` field of `SKILL.md`. |
| **User story (US)** | A feature described from the point of view of the person who uses it, with its priority (P1, P2, P3). |
| **YAML** | A text format for structured data (`key: value`). |
