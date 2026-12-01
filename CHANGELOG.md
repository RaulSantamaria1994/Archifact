# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- Claude Code plugin version is `1.0.0`. `SECURITY.md` lists 1.0.x. The README points to the GitHub release and the `archifact.skill` download.

## [1.0.0] - 2026-12-01

### Added
- Project documentation: constitution, specification, plan, data model, contracts, tasks, `AGENTS.md` and `CONTRIBUTING.md` (#1).
- `LICENSE` with the MIT license (T002, #2).
- `CHANGELOG.md` in the Keep a Changelog format (T003).
- `CODE_OF_CONDUCT.md` with the Contributor Covenant 2.1 (T005).
- `SECURITY.md` with GitHub private vulnerability reporting and a first answer within 7 days (T006).
- `pyproject.toml` with the `ruff` and `pytest` configuration (T007).
- `tools/requirements.txt` with `PyYAML` 6.0.4, `pytest` 9.2.0 and `ruff` 0.17.6 (T008).
- Template for architecture cards, `references/architectures/_TEMPLATE.md` (T009).
- Template for stack cards, `references/stacks/_TEMPLATE.md` (T010).
- Template for technology cards, `references/technologies/_TEMPLATE.md` (T011).
- Validator fixtures in `tools/tests/fixtures/`: a valid and an invalid copy of the repository structure (T012).
- Tests for the validator, `tools/tests/test_validate_references.py`: 18 tests that cover V-01 to V-11 and the command line (T013).
- Validator `tools/validate_references.py`, with the matrix rule V-10 in `tools/validate_matrix.py`; 19 tests pass (T014).
- Continuous integration: `.github/workflows/validate.yml` runs the validator, `ruff` and `pytest` on each pull request to `main` (T015).
- `skills/archifact/SKILL.md`: purpose, principles, the 6-step workflow, special cases and reference map (T017).
- `references/workflow/1-INTERVIEW.md`: drivers, constraints, profile template and an example (T018).
- `references/workflow/2-DECISION.md`: layers, decision algorithm (steps 1 to 5), complexity table and stack choice (T019).
- `references/workflow/3-REPORT.md`: report rules, the 15-section template and a short example (T020).
- `assets/ADR-TEMPLATE.md`: ADR template with the sections Context, Decision, Alternatives and Consequences (T021).
- `assets/C4-MERMAID-TEMPLATE.md`: Mermaid C4 context and container diagram templates (T022).
- Pilot cards `MODULAR-MONOLITH.md`, `FASTAPI.md` and `DATABASES.md`, and the 3 `_INDEX.md` files (T023).
- 6 deployment architecture cards: layered monolith, microservices, serverless, event-driven, microkernel, and pipes and filters (T024).
- 8 code architecture cards: layered, hexagonal, clean and onion, DDD, vertical slice, CQRS, event sourcing, and MVC, MVP and MVVM (T025).
- 5 frontend architecture cards: rendering strategies, feature-sliced design, state management, backend for frontend, and micro-frontends (T026).
- Links between the 20 architecture cards: `related`, `evolves_to` and the "Works well with" links, and the `idiomatic_architectures` of `FASTAPI.md` (T027).
- Decision matrix in `references/workflow/2B-DECISION-MATRIX.md`: the fit (0–3) of the 20 architectures for the 38 values of the 13 scored drivers, linked from step 2 of `2-DECISION.md` (T028).
- 11 test cases of story 1 in `skills/archifact/evals/`, each with its prompt, its expected result, 2 to 5 specific graders and the 4 common graders (T029).
- 7 stack cards: React, Next.js, Angular, Nuxt, Django, Spring Boot and NestJS (T030).
- The 8 stack cards listed in `references/stacks/_INDEX.md` (T031).
- Special cases in `SKILL.md` for a stack without a card (FR-011) and for out of scope (T032).
- Run of the 11 story-1 eval cases with and without the skill; reports live in the local workspace `skills/archifact-workspace/iteration-1/` and are not versioned (T033).
- Graded iteration-1 evals, `benchmark.json` and the skill-creator viewer; waiting for the person's `feedback.json` (T034).
- Extra decision rules for high-traffic APIs, real time and live-system evolution, plus FastAPI cache and horizontal scaling; story-1 evals reach SC-001, SC-002 and SC-003 on iteration 2 (T035).
- 2 test cases of story 2 in `skills/archifact/evals/`: `imposed-stack-angular-spring` and `user-asks-microservices-solo-dev`, each with 4 specific graders and the 4 common graders (T036).
- Step 6 (imposed architecture) and the check for incompatible constraints (FR-005) in `references/workflow/2-DECISION.md` (T037).
- Run of the 13 story-1 and story-2 eval cases with and without the skill; reports live in the local workspace `skills/archifact-workspace/iteration-3/` and are not versioned (T038). SC-004 is met (2/2 imposed cases). Story 1 stays above SC-001, SC-002 and SC-003.
- 2 test cases of story 3 in `skills/archifact/evals/`: `vague-description-asks-questions` (3 specific graders, no common graders) and `unknown-values-uses-defaults` (3 specific graders and the 4 common graders) (T039).
- Interview rules in `references/workflow/1-INTERVIEW.md`: ask missing critical drivers, at most 5 questions per round and 2 rounds, and declared default values (T040).
- Run of the 15 story-1, 2 and 3 eval cases with and without the skill; reports live in the local workspace `skills/archifact-workspace/iteration-4/` and are not versioned (T041). SC-005 is met (the vague case asks before recommending). Story 1 stays above SC-001, SC-002 and SC-003. Story 2 stays at SC-004. "I do not have a deadline" now uses D06 = 3–12 months.
- 1 test case of story 4 in `skills/archifact/evals/`: `no-stack-suggests-stack` (4 specific graders and the 4 common graders) (T042).
- 6 technology cards: messaging, caching, auth, hosting-deploy, observability and testing (T043).
- The 7 technology cards listed in `references/technologies/_INDEX.md` (T044).
- Rule 3 (no stack, FR-012) in `references/workflow/2-DECISION.md`: propose a stack from the index and justify it (T045).
- Run of the 16 story-1 to 4 eval cases with and without the skill; reports live in the local workspace `skills/archifact-workspace/iteration-5/` and are not versioned (T046). The no-stack case passes. Stories 1 to 3 stay above SC-001 to SC-005. Every Technologies row now names an alternative.
- Tests for the freshness checker, `tools/tests/test_check_freshness.py`: 8 tests for the 3 age limits, the SPEC old-card scenario and the command line (T047).
- Freshness checker `tools/check_freshness.py`: lists cards older than architecture 365, stack 90 or technology 180 days and exits with code 1 (T048).
- SPEC scenario `validator-reports-missing-field` in `tools/tests/test_validate_references.py`: a card without `last_reviewed` makes the validator print the file, the field and how to fix it, and exit with code 1 (T049).
- Monthly GitHub Action `.github/workflows/freshness.yml`: on day 1 of each month it runs `check_freshness.py` and opens an issue with the outdated cards (T050).
- Issue templates `NEW-STACK.md`, `KNOWLEDGE-UPDATE.md` and `WRONG-RECOMMENDATION.md` in `.github/ISSUE_TEMPLATE/` (T051).
- Manual test of SC-008: adding the fictitious stack `fictitious` changed 3 recipe items (card, index, eval case) and did not change `SKILL.md`; the test PR was closed without merging (T052).
- 9 eval cases to reach 25 (SC-009): Nuxt, NestJS, serverless, microkernel, pipes and filters, incompatible constraints, mobile out of scope, ADR on request, and a React SPA (T053).
- Trigger eval set `tests/trigger-queries.json`: 10 queries that must invoke the skill and 10 near-miss queries that must not (T054).
- Final eval run of the 25 cases, 3 runs with the skill and 3 without; reports live in the local workspace `skills/archifact-workspace/iteration-6/` and are not versioned (T056). SC-001 93.5 %, SC-002 +34 points, SC-003 to SC-009 met.
- Claude Code plugin manifests `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. This is one install path, not the only host (T057).
- Packaged `archifact.skill` with skill-creator `package_skill.py`. The archive excludes `evals/` and does not include `archifact-workspace/` (T058). The `.skill` file is not versioned.
- `README.md` with install steps for Cursor, Claude Code, claude.ai, GitHub Copilot and Gemini CLI, plus one real eval report (T059).
- First public release of the Archifact skill (T060).

### Changed
- Spec 001 is host-agnostic: any agent that loads Agent Skills. Specification 002 (MCP) targets any MCP client.
- `SKILL.md` description rewritten so vague "build an app" requests invoke the skill and near-miss queries do not (T055, SC-006 8/8 on held-out).
- Task T004 becomes the translation of the repository into English (decision R-10, #4).
- The repository does not include a `.gitignore`: exclusions are local (decision R-13, #4).
- The whole repository is translated into English, and the language rules now require English (T004).
- `DATA-MODEL.md` §5.1 defines the Markdown format of the decision matrix, and V-10 checks it.
- D04 ("Known stack") is no longer scored: it only chooses the stack (new `PLAN.md` §4.3, FR-024 and decision R-14).
- The decision matrix is created in T028 with all its values, not in T019 with `?` cells. V-10 only checks a file that has the `## Decision matrix` section.

- Links between cards are completed in T027, once the 20 architecture cards exist; until then a card links only to existing cards.
- The `b2b-saas-multitenant` case expects layered or hexagonal code (complexity ≤ 3) instead of DDD (complexity 4), to agree with SC-003.
- Constitution 1.3.1: the tables of the decision matrix are exempt from the 6-column limit (§5.3).

### Fixed
- The validator found the matrix section when a sentence quoted `## Decision matrix`; it now needs the exact title line (T019).

[Unreleased]: https://github.com/RaulSantamaria1994/Archifact/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/RaulSantamaria1994/Archifact/releases/tag/v1.0.0
