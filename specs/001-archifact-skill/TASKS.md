# Tasks: Archifact skill

**Input:** [`SPEC.md`](SPEC.md), [`PLAN.md`](PLAN.md), [`DATA-MODEL.md`](DATA-MODEL.md), [`contracts/`](contracts/), [`RESEARCH.md`](RESEARCH.md)

## Contents
- [How to read this file](#how-to-read-this-file)
- [Phase 1 · Setup](#phase-1--setup)
- [Phase 2 · Foundation](#phase-2--foundation-blocks-all-stories)
- [Phase 3 · Story 1 (MVP)](#phase-3--story-1-recommendation-adapted-to-the-stack-p1--mvp)
- [Phase 4 · Story 2](#phase-4--story-2-respect-for-constraints-p2)
- [Phase 5 · Story 3](#phase-5--story-3-interview-when-data-is-missing-p2)
- [Phase 6 · Story 4](#phase-6--story-4-stack-and-technology-suggestion-p3)
- [Phase 7 · Story 5](#phase-7--story-5-knowledge-maintenance-p3)
- [Phase 8 · Closing and release](#phase-8--closing-and-release)
- [Dependencies](#dependencies)

## How to read this file

- **Format:** `- [ ] T000 [P] [USn] Description with the exact path`
  - `[P]`: it can be done at the same time as other `[P]` tasks of the same phase, in different branches. One agent does a single task at a time.
  - `[USn]`: user story of `SPEC.md` that it belongs to.
  - 🛑: checkpoint. The AI presents the result in the PR and does not continue until the person approves it.
  - **(person):** a person does it, not the AI.
- **Each task is one change:** one branch, one PR and one merge ([`CONTRIBUTING.md` §4](../../CONTRIBUTING.md#4-branch-workflow)).
- **A task is done** when its PR is merged ([constitution §8.3](../../.specify/memory/CONSTITUTION.md#83-definition-of-done-all-tasks)).
- **If something is ambiguous:** stop and ask.
- **Paths:** the ones that start with `references/` hang from `skills/archifact/`.

---

## Phase 1 · Setup

- [X] T001 🛑 (person) Configure GitHub: merge options and protection of `main` ([`CONTRIBUTING.md` §2](../../CONTRIBUTING.md#2-initial-github-setup-once)), except the status checks rule
- [X] T002 [P] Create `LICENSE` with the MIT text, the year 2026 and the repository owner
- [X] T003 [P] Create `CHANGELOG.md` in the Keep a Changelog format, with the `[Unreleased]` section
- [X] T004 Translate the whole repository into English ([`RESEARCH.md` R-10](RESEARCH.md#r-10--language)). It blocks T005–T060: no other task starts until its merge.
  1. Translate the content of every file in the repository. Do not change file names or identifiers (`T0NN`, `FR-0NN`, `SC-0NN`, `V-NN`, `R-NN`, `D01`–`D14`, `US1`–`US5`).
  2. Change the language rules to English: constitution §5.2 and §6 (documentation, docstrings and comments), `CONTRIBUTING.md` §5 (commit description), the `name` field of the card contracts and task T005 (Contributor Covenant in English). The skill still answers in the user's language (FR-019).
  3. Add this exception to constitution §5.2: test data that checks FR-019 may be in another language. Bump the constitution to version 1.3.0.
  4. Change the CHANGELOG sections to the English Keep a Changelog ones (`Added`, `Changed`, `Fixed`…) and its link to the English version.
  5. Update the links with an anchor (`#…`) to the new headings.
  6. Check that `LC_ALL=C.UTF-8 grep -rnP "[\x{00C0}-\x{00D6}\x{00D8}-\x{00F6}\x{00F8}-\x{00FF}\x{00A1}\x{00BF}]" --exclude-dir=.git .` returns no results (accented letters and Spanish punctuation, excluding the math signs × and ÷) and that there are no broken internal links. Put the result of both checks in the PR description.
- [X] T005 [P] Create `CODE_OF_CONDUCT.md` with Contributor Covenant 2.1 in English
- [X] T006 [P] Create `SECURITY.md`: how to report a problem and within how many days the project answers (7 days)
- [X] T007 [P] Create `pyproject.toml` with the configuration of [`PLAN.md` §5.2](PLAN.md#52-code-and-content-repository-root)
- [X] T008 [P] Create `tools/requirements.txt` with `PyYAML`, `pytest` and `ruff` in their current stable versions, pinned with `==`

**Checkpoint:** `main` is protected and has the standard files.

---

## Phase 2 · Foundation (blocks all stories)

⚠️ No story starts until this phase ends.

**Templates**
- [X] T009 [P] Create `references/architectures/_TEMPLATE.md` following [`contracts/ARCHITECTURE-CARD.md`](contracts/ARCHITECTURE-CARD.md), with one line per section that explains what goes in it
- [X] T010 [P] Create `references/stacks/_TEMPLATE.md` following [`contracts/STACK-CARD.md`](contracts/STACK-CARD.md)
- [X] T011 [P] Create `references/technologies/_TEMPLATE.md` following [`contracts/TECHNOLOGY-CARD.md`](contracts/TECHNOLOGY-CARD.md)

**Validator and continuous integration (tests first)**
- [X] T012 Create `tools/tests/fixtures/` with 1 valid and 1 invalid card per type, 1 valid and 1 invalid test case, and 1 valid and 1 invalid matrix
- [X] T013 Write `tools/tests/test_validate_references.py` with at least 1 test per rule V-01 to V-11 ([`DATA-MODEL.md` §9](DATA-MODEL.md#9-validation-rules)). Check that all of them fail.
- [X] T014 Implement `tools/validate_references.py` until all the tests of T013 pass
- [X] T015 Create `.github/workflows/validate.yml`: a job named `validate` that, on each PR to `main`, runs the validator, `ruff check`, `ruff format --check` and `pytest`
- [X] T016 🛑 (person) Turn on the "Require status checks to pass" rule with the `validate` check in the `protect-main` ruleset ([`CONTRIBUTING.md` §2.2](../../CONTRIBUTING.md#22-protecting-main))

**Skill**
- [X] T017 Create `skills/archifact/SKILL.md` following [`contracts/SKILL-MD.md`](contracts/SKILL-MD.md)
- [X] T018 Create `references/workflow/1-INTERVIEW.md` with the driver table ([`DATA-MODEL.md` §1](DATA-MODEL.md#1-driver)), the constraints (§2), the profile template (§3) and 1 example of a description with the resulting profile. No question rules (they arrive in T040).
- [X] T019 Create `references/workflow/2-DECISION.md` with steps 1 to 5 of [`PLAN.md` §4.2](PLAN.md#42-decision-algorithm) and a `## Stack choice` section with rules 1, 2 and 4 of [`PLAN.md` §4.3](PLAN.md#43-stack-choice). Do not create the `## Decision matrix` section: T028 creates it with all its values.
- [X] T020 Create `references/workflow/3-REPORT.md` following [`contracts/REPORT.md`](contracts/REPORT.md), with a short example report
- [X] T021 [P] Create `skills/archifact/assets/ADR-TEMPLATE.md` with the MADR sections: Context, Decision, Alternatives and Consequences
- [X] T022 [P] Create `skills/archifact/assets/C4-MERMAID-TEMPLATE.md` with a context diagram and a container diagram, with `<...>` placeholders

**Base content**

> **Links between cards (decision of the owner):** until T027, a card links only to cards that already exist (rule V-05). It names the other cards as code, for example `microservices`. T027 completes the links.

- [X] T023 🛑 Create the pilot cards `references/architectures/deployment/MODULAR-MONOLITH.md`, `references/stacks/FASTAPI.md` and `references/technologies/DATABASES.md`, plus the 3 `_INDEX.md` files (table: `id`, name, one-line description and link). Apply the person's corrections to the templates too.
- [X] T024 [P] Create the other 6 cards of `references/architectures/deployment/` ([`DATA-MODEL.md` §4.1](DATA-MODEL.md#41-exact-list-of-cards-id)) with the same format as the pilot
- [X] T025 [P] Create the 8 cards of `references/architectures/code/`
- [X] T026 [P] Create the 5 cards of `references/architectures/frontend/`
- [X] T027 Add the 20 cards to `references/architectures/_INDEX.md`. Then, in every architecture card and in `references/stacks/FASTAPI.md`, fill `related`, `evolves_to` and `idiomatic_architectures` with the ids that now exist, and turn the card names of "Works well with" into links
- [X] T028 Create the `## Decision matrix` section in `references/workflow/2-DECISION.md` with all its values, following [`DATA-MODEL.md` §5](DATA-MODEL.md#5-decision-matrix). Calculate `small-shop-django-react`, `b2b-saas-multitenant` and `large-org-many-teams` by hand, put the calculations in the PR description and check that the architecture expected by `SPEC.md` wins. If the matrix does not fit in 200 lines, move it to `references/workflow/2B-DECISION-MATRIX.md` and link it.

**Checkpoint:** the foundation is ready and continuous integration is green.

---

## Phase 3 · Story 1: recommendation adapted to the stack (P1) 🎯 MVP

**Goal:** deliver a complete report for a description with all the data.
**Independent test:** the 11 cases of story 1 meet SC-001, SC-002 and SC-003.

**Test cases (first)**
- [X] T029 [US1] 🛑 Create the 11 cases of story 1 in `skills/archifact/evals/<id>/` following [`contracts/EVAL-CASE.md`](contracts/EVAL-CASE.md). In the PR, include a table with the case, a summary of the prompt and the `expected_outcome` for the person to review.

**Implementation**
- [X] T030 [P] [US1] Create the other 7 cards of `references/stacks/` with the same format as `FASTAPI.md`
- [X] T031 [US1] Add the 8 cards to `references/stacks/_INDEX.md`
- [X] T032 [US1] Complete the special cases "stack without a card" (FR-011) and "out of scope" in `SKILL.md`

**Evaluation**
- [X] T033 [US1] Run the 11 cases with `skill-creator`, with and without the skill (1 run per case). Save them in `skills/archifact-workspace/iteration-1/`, with `timing.json`. This task does not change versioned files: its PR only marks the task and summarizes the results.
- [X] T034 [US1] 🛑 Grade, generate `benchmark.json` and the viewer with `generate_review.py`, and deliver it to the person. Wait for their `feedback.json`.
- [X] T035 [US1] Fix and iterate (5 iterations at most, one branch for all of them) until SC-001, SC-002 and SC-003 are met. If they are not met in the fifth one, stop and report.

**Checkpoint:** working MVP. CHANGELOG → `[0.1.0]`.

---

## Phase 4 · Story 2: respect for constraints (P2)

**Independent test:** the 2 cases of story 2 meet SC-004.

- [X] T036 [US2] 🛑 Create the 2 cases of story 2 in `skills/archifact/evals/`, with the review table in the PR
- [X] T037 [US2] Add to `references/workflow/2-DECISION.md` step 6 of [`PLAN.md` §4.2](PLAN.md#42-decision-algorithm) and the rule for incompatible constraints (FR-005)
- [X] T038 [US2] Run the cases of stories 1 and 2. Iterate until SC-004 is met without lowering the results of story 1.

**Checkpoint:** stories 1 and 2 work.

---

## Phase 5 · Story 3: interview when data is missing (P2)

**Independent test:** the 2 cases of story 3 meet SC-005.

- [X] T039 [US3] 🛑 Create the 2 cases of story 3. `vague-description-asks-questions` does not have the common graders.
- [X] T040 [US3] Add the interview rules to `references/workflow/1-INTERVIEW.md`: ask the critical drivers, at most 5 questions per round and 2 rounds, and declared default values (FR-003, FR-004)
- [X] T041 [US3] Run the cases of stories 1, 2 and 3. Iterate until SC-005 is met without regressions.

**Checkpoint:** stories 1 to 3 work.

---

## Phase 6 · Story 4: stack and technology suggestion (P3)

**Independent test:** the case of story 4 meets its graders.

- [X] T042 [US4] 🛑 Create the `no-stack-suggests-stack` case
- [X] T043 [P] [US4] Create the other 6 cards of `references/technologies/` with the same format as `DATABASES.md`
- [X] T044 [US4] Add the 7 cards to `references/technologies/_INDEX.md`
- [X] T045 [US4] Add rule 3 of [`PLAN.md` §4.3](PLAN.md#43-stack-choice) (propose a stack when there is none, FR-012) to the `## Stack choice` section of `references/workflow/2-DECISION.md`
- [X] T046 [US4] Run all the cases. Iterate until the new case passes without regressions.

**Checkpoint:** stories 1 to 4 work. CHANGELOG → `[0.2.0]`.

---

## Phase 7 · Story 5: knowledge maintenance (P3)

**Independent test:** the 3 scenarios of story 5 pass. They are `pytest` tests and a manual test, not evals.

- [X] T047 [US5] Write `tools/tests/test_check_freshness.py` (scenario `freshness-detects-old-card` and the 3 age limits). Check that they fail.
- [X] T048 [US5] Implement `tools/check_freshness.py` until the tests of T047 pass. Exit code `1` if there are outdated cards.
- [X] T049 [P] [US5] Add the `validator-reports-missing-field` scenario to `tools/tests/test_validate_references.py`, if T013 does not cover it yet
- [X] T050 [P] [US5] Create `.github/workflows/freshness.yml`: on day 1 of each month it runs `check_freshness.py` and, if it fails, opens an issue with the list
- [X] T051 [P] [US5] Create `.github/ISSUE_TEMPLATE/NEW-STACK.md`, `KNOWLEDGE-UPDATE.md` and `WRONG-RECOMMENDATION.md` (the last one asks for the prompt, the answer received and the expected answer)
- [X] T052 [US5] Test the `new-stack-without-skill-changes` scenario: in a temporary branch, add a fictitious stack with [`CONTRIBUTING.md` §9.1](../../CONTRIBUTING.md#91-add-a-stack) and check SC-008. Close the test PR without merging and write down the result in the PR of this task.

**Checkpoint:** maintenance is automated. CHANGELOG → `[0.3.0]`.

---

## Phase 8 · Closing and release

- [X] T053 🛑 Create 9 more cases to reach 25 (SC-009): first 1 for each stack and each deployment architecture that has no case yet. Add their scenario to `SPEC.md` first.
- [X] T054 🛑 Create `tests/trigger-queries.json` with 20 queries: 10 that must trigger the skill and 10 edge cases that must not (example: "explain what CQRS is")
- [X] T055 Optimize the `description` of `SKILL.md` with the `skill-creator` optimizer (5 iterations) until SC-006 is met. Put the previous and the new version in the PR.
- [X] T056 Final run: all the cases, 3 runs each. Check SC-001 to SC-009 and put the results table in the PR.
- [X] T057 [P] Create `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` following the official Claude Code plugin documentation. This is one install path, not the only host. Test the installation.
- [X] T058 Package the `.skill` with the `skill-creator` script. Check that it does not include `evals/` or `archifact-workspace/`.
- [X] T059 Complete `README.md`: installation in Agent Skills hosts (Cursor, Claude Code, claude.ai, GitHub Copilot, Gemini CLI), and 1 real example report
- [ ] T060 🛑 Open the `chore/release-1.0.0` PR that moves the CHANGELOG to `[1.0.0]`. After the merge, the person creates the `v1.0.0` tag and the GitHub release with the `.skill` attached.

---

## Dependencies

| Phase | Depends on | Blocks |
|---|---|---|
| 1 · Setup | — | 2 |
| 2 · Foundation | 1 | 3, 4, 5, 6, 7 |
| 3 · Story 1 (MVP) | 2 | 4, 5, 6 (because of the regression runs) |
| 4 · Story 2 | 3 | 8 |
| 5 · Story 3 | 3 | 8 |
| 6 · Story 4 | 3 | 8 |
| 7 · Story 5 | 2 | 8 |
| 8 · Closing | 4, 5, 6, 7 | — |

**In parallel (several people or agents):** when phase 3 ends, phases 4, 5 and 6 can move forward at the same time in different branches. Phase 7 can start when phase 2 ends.

## Strategy

1. **MVP first:** phases 1, 2 and 3. Validate with the person at the checkpoint.
2. **Incremental:** one story at a time. Each one is tested alone and does not break the previous ones.
3. **One task, one branch, one PR:** a person always does the merge.
