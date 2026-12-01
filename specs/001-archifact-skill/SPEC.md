# Specification: Archifact skill

**Branch:** `001-archifact-skill`
**Created:** 2026-11-25
**Status:** Draft
**Input (user description, translated):** "I want to build a skill that adapts the software architecture to the project you want to build. You explain the project and it tells you which architecture to use. It adapts to the framework you use, because React is not the same as Python. It will suggest the development technologies you can use, but it will adapt to what you ask for."

This document states **what** the skill does and **why**. The **how** is in [`PLAN.md`](PLAN.md).

## Contents
1. [User scenarios and testing](#1-user-scenarios-and-testing)
2. [Requirements](#2-requirements)
3. [Success criteria](#3-success-criteria)
4. [Assumptions](#4-assumptions)
5. [Out of scope](#5-out-of-scope)

---

## 1. User scenarios and testing

Each user story can be tested on its own and delivers value by itself.
Each acceptance scenario has an identifier (in `code`), which is the name of its test case.

### Story 1 · Recommendation adapted to the stack (Priority: P1) 🎯 MVP

A person describes their project and the stack they will use. They get the architecture for each layer (deployment, code and frontend), the folder structure for their stack and the reasons for the choice.

**Why this priority:** it is the main value of the product. Without it there is no product.

**Independent test:** with a complete description (team, deadline, users, stack), the skill delivers a complete report without asking questions.

**Acceptance scenarios**

| ID | Given | When | Then |
|---|---|---|---|
| `small-shop-django-react` | An online shop for a small business, 2 people who know Django and React, 300 products, launch in 3 months | They ask how to structure it | Recommends a monolith (layered or modular) with Django apps and React; no microservices, CQRS or event sourcing; at least 1 evolution signal |
| `internal-crud-dashboard` | An internal dashboard for 20 employees that manages customers and orders | They ask for the architecture | Recommends a layered monolith with complexity ≤ 2 |
| `static-landing-page` | An informational website of 5 pages without registered users | They ask for the architecture | Recommends static site generation (SSG) without a backend |
| `b2b-saas-multitenant` | A B2B SaaS where each client company has its own data, built by a team of 6 people | They ask for the architecture | Recommends a modular monolith with 1 module per business area, data isolation per client, and layered or hexagonal code (complexity ≤ 3) |
| `realtime-chat` | A chat app with real-time messages and presence | They ask for the architecture | Recommends event-driven with WebSockets |
| `fintech-ledger-audit` | A financial app with accounting that requires a full audit trail | They ask for the architecture | Recommends hexagonal, and event sourcing **only** in the accounting module |
| `large-org-many-teams` | A platform with more than 30 people in 8 teams and parts with different loads | They ask for the architecture | Recommends microservices and justifies it with the team size |
| `high-traffic-public-api-fastapi` | A public API with FastAPI and more than 10,000 concurrent users | They ask for the architecture | Recommends hexagonal or vertical slice, with caching and horizontal scaling |
| `nextjs-content-plus-app` | A Next.js website with public content and a private area | They ask for the architecture | Recommends mixed rendering: SSG or ISR for the content, SSR or RSC for the private area |
| `legacy-monolith-evolution` | An 8-year-old monolith that the team wants to modernize | They ask how to evolve it | Recommends a gradual migration (strangler fig), not a full rewrite |
| `unsupported-stack-elixir` | A project in Elixir and Phoenix | They ask for the architecture | States that it has no card for that stack and applies the general principles |

### Story 2 · Respect for constraints (Priority: P2)

A person imposes technologies or an architecture. The skill respects them, adapts the rest to them and explains the risks if there are any.

**Why this priority:** without it, the skill ignores what the user has already decided and stops being useful.

**Independent test:** with an explicit constraint, the report uses what was imposed and labels it `[IMPOSED]`.

| ID | Given | When | Then |
|---|---|---|---|
| `imposed-stack-angular-spring` | The company requires Angular and Spring Boot | They ask for the architecture | Uses Angular and Spring Boot, with the folder structure of those stacks |
| `user-asks-microservices-solo-dev` | A single person asks for microservices for their first product | They ask for the architecture | Uses microservices, shows the modular monolith in "Alternatives" with its score and explains the cost in "Risks" |

### Story 3 · Interview when data is missing (Priority: P2)

If the description lacks the critical data, the skill asks before recommending. If the user does not know the answer, it uses default values and declares them.

**Why this priority:** a recommendation based on invented data is worse than no recommendation.

**Independent test:** with a one-sentence description, the skill asks questions and does not deliver the report.

| ID | Given | When | Then |
|---|---|---|---|
| `vague-description-asks-questions` | The description is "I want to build an app" | They ask for the architecture | Asks 5 questions or fewer and does not deliver the report in that answer |
| `unknown-values-uses-defaults` | The user says they do not know how many users they will have or the deadline | They ask for the architecture | Uses the default values and lists them in "Assumptions" |

### Story 4 · Stack and technology suggestion (Priority: P3)

If the user has no stack, the skill proposes one. For each need (database, authentication, deployment…) it suggests a technology and an alternative.

**Why this priority:** it adds value, but most users already have a stack.

**Independent test:** without a stack, the report proposes a justified one and a technology table.

| ID | Given | When | Then |
|---|---|---|---|
| `no-stack-suggests-stack` | A team of 3 people without a chosen stack builds a booking app | They ask for the architecture | Proposes a stack with its justification and a table of `[SUGGESTED]` technologies, each with its alternative |

### Story 5 · Knowledge maintenance (Priority: P3)

The person who maintains the repository adds and updates cards following a fixed process, and gets automatic warnings.

**Why this priority:** knowledge goes out of date. Without a process, the skill gets worse over time.

**Independent test:** adding a stack by following `CONTRIBUTING.md` works without changing `SKILL.md`.

| ID | Given | When | Then |
|---|---|---|---|
| `validator-reports-missing-field` | A card without `last_reviewed` | The validator runs | It shows the file, the missing field and how to fix it, and exits with code 1 |
| `freshness-detects-old-card` | A stack card reviewed 100 days ago | The freshness checker runs | It lists the card as outdated |
| `new-stack-without-skill-changes` | A new stack added with the recipe | A recommendation with that stack is requested | The skill uses the new card without changes to `SKILL.md` |

### Closing coverage (SC-009)

These 9 eval cases cover stacks and deployment architectures that had no case. They bring the suite to 25 cases.

| ID | Given | When | Then |
|---|---|---|---|
| `vue-nuxt-content-site` | A team of 3 that knows Nuxt builds a public content site of 40 articles | They ask for the architecture | Uses Nuxt; recommends SSG or ISR for the articles; folder structure follows the Nuxt card |
| `nestjs-internal-api` | A team of 5 that knows NestJS builds an internal bookings API | They ask for the architecture | Uses NestJS; recommends a modular monolith with 1 NestJS module per business area |
| `serverless-webhook-worker` | A team of 2 with a budget under €50 processes image uploads with irregular peaks | They ask for the architecture | Recommends serverless as the deployment architecture |
| `microkernel-plugin-cms` | A CMS that customers extend with their own features, team of 6, medium domain | They ask for the architecture | Recommends microkernel with a core and plug-ins |
| `pipes-filters-photo-lab` | A print shop app that resizes, watermarks and queues photos in order | They ask for the architecture | Recommends pipes and filters as the deployment architecture |
| `incompatible-constraints-aws-azure` | The user imposes only AWS and only Azure | They ask for the architecture | Asks which constraint rules and does not deliver the report in that answer |
| `out-of-scope-mobile-with-web` | A team builds a Next.js shop and also wants an iOS app | They ask for the architecture | Delivers the web report; states that mobile is out of scope; warns in "Risks and warnings" |
| `user-asks-for-adr` | A complete project description that also asks for an ADR | They ask for the architecture | Delivers the report and includes the ADR section |
| `react-spa-kanban` | A team of 3 that knows React builds a private kanban board with no SEO need | They ask for the architecture | Uses React; folder structure follows the React card |

### Edge cases

| Situation | Expected behavior |
|---|---|
| Two incompatible constraints ("only AWS" and "only Azure") | Asks which one rules. Does not recommend until it is resolved. |
| A request about mobile, or about data and AI | States that it is out of the scope of this version, applies the general principles and warns about it in "Risks and warnings". |
| A conceptual question ("what is CQRS?") | The skill is not triggered (measured in the trigger tests). |
| The user changes a piece of data after the report | Recalculates and delivers a new complete report. |
| A card in use exceeds its age limit | The report warns about it in "Risks and warnings". |

---

## 2. Requirements

### 2.1 Functional requirements

**Input and interview**
- **FR-001:** The skill MUST accept a project description in natural language.
- **FR-002:** The skill MUST obtain the value of the 14 drivers defined in [`DATA-MODEL.md`](DATA-MODEL.md#1-driver).
- **FR-003:** If a critical driver is missing, the skill MUST ask: at most 5 questions per round and 2 rounds.
- **FR-004:** After 2 rounds, the skill MUST use the default value of each missing driver and list it in "Assumptions".
- **FR-005:** When constraints are incompatible with each other, the skill MUST ask which one rules before recommending.

**Decision**
- **FR-006:** The skill MUST respect all the user's constraints.
- **FR-007:** The skill MUST discard the architectures that break a constraint.
- **FR-008:** The skill MUST score the architectures with the method of [`PLAN.md`](PLAN.md#42-decision-algorithm) and choose one per layer: deployment, code and frontend (the last one only if the product has a web interface).
- **FR-009:** If the user imposes an architecture, the skill MUST use it and show the top-scoring one in "Alternatives".

**Adaptation to the stack**
- **FR-010:** The skill MUST translate the architecture to the stack: folder structure, concept equivalences and libraries.
- **FR-011:** If the stack has no card, the skill MUST say so and apply the general principles.
- **FR-012:** If the user has no stack, the skill MUST propose one and justify it.
- **FR-013:** The skill MUST label each technology as `[IMPOSED]` or `[SUGGESTED]` and give an alternative for each one.
- **FR-024:** If the team knows a stack (D04) and no stack is imposed, the skill MUST use the known stack and state in "Recommendation" that it was chosen because the team knows it. D04 MUST NOT change the architecture scores.

**Report**
- **FR-014:** The skill MUST deliver the report in the format of [`contracts/REPORT.md`](contracts/REPORT.md).
- **FR-015:** The report MUST define every technical term it uses.
- **FR-016:** The report MUST include measurable evolution signals.
- **FR-017:** The report MUST warn when a card in use exceeds its age limit.
- **FR-018:** The skill MUST include an ADR only if the user asks for it.
- **FR-019:** The skill MUST answer in the user's language.
- **FR-020:** The skill MUST NOT generate application code or create projects.

**Maintenance**
- **FR-021:** Each card MUST be automatically validated with the rules of [`DATA-MODEL.md`](DATA-MODEL.md#9-validation-rules).
- **FR-022:** Cards that exceed their age limit MUST be detected automatically.
- **FR-023:** Adding a stack MUST require only 3 changes: the card, its line in the index and 1 test case.

### 2.2 Key entities

Defined in [`DATA-MODEL.md`](DATA-MODEL.md): Driver, Constraint, Project profile, Architecture card, Stack card, Technology card, Decision matrix, Report and Test case.

---

## 3. Success criteria

| ID | Criterion | How it is measured | Target |
|---|---|---|---|
| SC-001 | Pass rate with the skill | Passed graders ÷ total graders, average of 3 runs per case | ≥ 85 % |
| SC-002 | Improvement over not using the skill | Pass rate with the skill − pass rate without the skill | ≥ 25 points |
| SC-003 | No overengineering | Cases `small-shop-django-react`, `internal-crud-dashboard`, `static-landing-page` and `b2b-saas-multitenant` that recommend an architecture with complexity ≥ 4 that the user did not ask for | 0 cases |
| SC-004 | Respect for constraints | Story 2 cases that use what was imposed | 100 % |
| SC-005 | Asks when data is missing | The `vague-description-asks-questions` case asks before recommending | 100 % |
| SC-006 | Correct triggering | Held-out trigger queries, scored from name and description only, on a host-agnostic agent | ≥ 90 % |
| SC-007 | Controlled cost | Average tokens per run compared with the previous version | ≤ +15 % |
| SC-008 | Simple maintenance | Files changed when adding a stack | Exactly 3 |
| SC-009 | Coverage | Number of test cases | ≥ 25 |

---

## 4. Assumptions

- The user can describe their project but does not need to know about architecture.
- Any host that loads Agent Skills (`SKILL.md`) can run the skill. Examples: Cursor, Claude Code, GitHub Copilot and Gemini CLI.
- Specification 002 will expose the same knowledge as an MCP server for any MCP client.
- The repository is maintained by a person who reviews the 🛑 checkpoints.
- The cards are written by checking the official documentation of each technology.

---

## 5. Out of scope

| What | When it arrives |
|---|---|
| Mobile (Flutter, Android, iOS, React Native) | Specification `003` |
| Data and AI (RAG, pipelines) | Specification `004` |
| More stacks (.NET, Go, Rails, Laravel, Express, Flask) | Specification `005` |
| Analysis of existing repositories | Specification `006` |
| MCP server for any MCP client | Specification `002` |
| Generating code or estimating infrastructure costs | Not planned |
