# Data model: Archifact skill

Entities that the skill handles, their fields and their validation rules.
The exact format of each file is in [`contracts/`](contracts/).

## Contents
1. [Driver](#1-driver)
2. [Constraint](#2-constraint)
3. [Project profile](#3-project-profile)
4. [Cards](#4-cards)
5. [Decision matrix](#5-decision-matrix)
6. [Score](#6-score)
7. [Report](#7-report)
8. [Test case](#8-test-case)
9. [Validation rules](#9-validation-rules)
10. [Relationships](#10-relationships)

---

## 1. Driver

A project characteristic that influences the decision. There are 14.
A **critical** driver is asked about if the description does not make it clear.

| ID | Driver | Question | Possible values | Default | Critical |
|---|---|---|---|---|---|
| D01 | Product type | What are you going to build? | web, API, web + API, desktop | web + API | Yes |
| D02 | Domain complexity | How many business rules does it have? | low (mostly create, read, update and delete), medium (flows with states), high (many changing rules or several subdomains) | medium | Yes |
| D03 | Team size | How many people write code? | 1–3, 4–10, 11–30, more than 30 | 1–3 | Yes |
| D04 | Known stack | Which languages or frameworks does the team master? | free list | none | No |
| D05 | Scale | How many concurrent users do you expect in the first year? | fewer than 100, 100–10,000, more than 10,000 | fewer than 100 | Yes |
| D06 | Deadline | When do you need the first version? | less than 3 months, 3–12 months, more than 12 months | 3–12 months | Yes |
| D07 | Expected lifetime | How long will it be used? | less than 1 year, 1–5 years, more than 5 years | 1–5 years | No |
| D08 | Infrastructure budget | How much can you spend per month on servers? | less than €50, €50–500, more than €500 | less than €50 | No |
| D09 | Consistency | Is it a problem if a piece of data takes a few seconds to update? | yes (strong), no (eventual) | yes | No |
| D10 | Real time | Must changes be seen instantly, as in a chat? | yes, no | no | No |
| D11 | Offline | Must it work without an internet connection? | yes, no | no | No |
| D12 | Regulation | Are there legal or audit requirements? | none, audit, strict (finance, health) | none | No |
| D13 | Integrations | How many external systems does it connect to? | 0–2, 3–10, more than 10 | 0–2 | No |
| D14 | Data volume | How much data will you store in the first year? | less than 10 GB, 10 GB–1 TB, more than 1 TB | less than 10 GB | No |

**D04 is not scored.** It has no fixed values, so the decision matrix has no D04 rows. The skill uses it only to choose the stack ([`PLAN.md` §4.3](PLAN.md#43-stack-choice)). The other 13 drivers are scored.

---

## 2. Constraint

Something the user imposes. The skill always respects it.

| Field | Type | Values |
|---|---|---|
| `type` | text | `imposed-technology`, `forbidden-technology`, `imposed-architecture`, `provider`, `max-budget` |
| `value` | text | What the user says. Example: "Angular" |

**Rule:** if two constraints are incompatible, the skill asks which one rules (FR-005).

---

## 3. Project profile

Result of the interview. It is the input of the decision algorithm.

| Field | Type | Description |
|---|---|---|
| `drivers` | list of 14 | Each element has `id`, `value` and `origin` (`user` or `assumed`) |
| `priorities` | list of ids | Drivers that the user marks as priorities (weight 3) |
| `constraints` | list of Constraint | It can be empty |
| `stack` | stack id, free text or empty | Empty if the user has no stack |

**Lifecycle:** `incomplete` (critical drivers are missing) → `complete` (all of them have a value) → `used` (there is a report).
If the user changes a piece of data, the profile goes back to `complete` and a new report is generated.

---

## 4. Cards

Knowledge files. There are 3 types and their format is in `contracts/`.

| Type | Folder | Contract | Age limit |
|---|---|---|---|
| Architecture | `references/architectures/<layer>/` | [ARCHITECTURE-CARD.md](contracts/ARCHITECTURE-CARD.md) | 365 days |
| Stack | `references/stacks/` | [STACK-CARD.md](contracts/STACK-CARD.md) | 90 days |
| Technology | `references/technologies/` | [TECHNOLOGY-CARD.md](contracts/TECHNOLOGY-CARD.md) | 180 days |

### 4.1 Exact list of cards (`id`)

| Folder | Cards |
|---|---|
| `architectures/deployment/` (7) | `layered-monolith`, `modular-monolith`, `microservices`, `serverless`, `event-driven`, `microkernel`, `pipes-and-filters` |
| `architectures/code/` (8) | `layered`, `hexagonal`, `clean-onion`, `ddd`, `vertical-slice`, `cqrs`, `event-sourcing`, `mvc-mvvm-family` |
| `architectures/frontend/` (5) | `rendering-strategies`, `feature-sliced-design`, `state-management`, `micro-frontends`, `bff` |
| `stacks/` (8) | `react`, `nextjs`, `angular`, `vue-nuxt`, `django`, `fastapi`, `spring-boot`, `nestjs` |
| `technologies/` (7) | `databases`, `messaging`, `caching`, `auth`, `hosting-deploy`, `observability`, `testing` |

**Total:** 35 cards.

---

## 5. Decision matrix

A table that states how well each architecture fits each driver value. It lives in `references/workflow/2-DECISION.md`.

| Element | Definition |
|---|---|
| Tables | 3, one per layer: deployment, code and frontend |
| Rows | Each possible value of D01–D03 and D05–D14. D04 has no rows ([§1](#1-driver)). Example: "D03 = 1–3" |
| Columns | The `id` of the architectures of that layer |
| Cells | Integer from 0 to 3: 0 = does not fit, 1 = fits with effort, 2 = fits, 3 = ideal fit |

**Consistency rule:** a 0 matches a condition in the card's "When to avoid it"; a 3 matches one in "When to use it".

### 5.1 Markdown format

The validator (V-10) and the skill find the matrix with these rules:

1. The matrix is in a section with the exact title `## Decision matrix`. Task T028 creates the whole section, with all its values; before T028 the section does not exist.
2. That section has 3 subsections with the exact titles `### Deployment`, `### Code` and `### Frontend`, in this order.
3. Each subsection has exactly 1 table.
4. The first header cell is `Driver value`. The other header cells are the architecture ids of that layer, in the order of [§4.1](#41-exact-list-of-cards-id).
5. The first cell of each row is a driver value with the format `<ID> = <value>`. The value is written as in the "Possible values" column of [§1](#1-driver). Example: `D05 = fewer than 100`.
6. If the matrix is moved to `2B-DECISION-MATRIX.md` (task T028), the same rules apply in that file.

**Example (deployment layer, first 2 columns and 2 rows)**

```markdown
## Decision matrix

### Deployment

| Driver value | layered-monolith | modular-monolith |
|---|---|---|
| D03 = 1–3 | 3 | 3 |
| D03 = more than 30 | 0 | 1 |
```

---

## 6. Score

It is calculated on each run and is not saved in any file.

| Field | Type | Description |
|---|---|---|
| `architecture_id` | id | Scored architecture |
| `layer` | `deployment`, `code` or `frontend` | Layer |
| `score` | integer ≥ 0 | Σ (weight × fit) |
| `discarded_by` | constraint or empty | If a hard filter discarded it |

---

## 7. Report

Final answer of the skill. Format in [`contracts/REPORT.md`](contracts/REPORT.md).

---

## 8. Test case

A folder in `evals/` with a prompt and the expected result. Format in [`contracts/EVAL-CASE.md`](contracts/EVAL-CASE.md).
Each case matches an acceptance scenario of [`SPEC.md`](SPEC.md) with the same identifier.

---

## 9. Validation rules

`tools/validate_references.py` applies them. Each rule has at least 1 test.

| ID | Rule |
|---|---|
| V-01 | Each card has all the mandatory frontmatter fields of its contract. |
| V-02 | The file name is the `id` in uppercase plus `.md`, and the `id` is not repeated anywhere in `references/`. Example: `id: fastapi` → `FASTAPI.md`. |
| V-03 | `last_reviewed` has the `YYYY-MM-DD` format and is not a future date. |
| V-04 | `sources` has at least 1 URL that starts with `https://`. |
| V-05 | The ids in `related`, `evolves_to` and `idiomatic_architectures` exist. |
| V-06 | Each card appears in the `_INDEX.md` of its folder, and each index line points to a card that exists. |
| V-07 | Internal Markdown links point to files that exist. |
| V-08 | Each file respects its line limit ([constitution §7](../../.specify/memory/CONSTITUTION.md#7-measurable-limits)). |
| V-09 | Each test case has `prompt.md`, `case.yaml` and at least 1 grader, and `name` equals the folder name. |
| V-10 | If a file has the `## Decision matrix` section, the matrix follows the format of [§5.1](#51-markdown-format), has no empty cells and no `?`, and all its cells are integers from 0 to 3. A file without that section is not checked. |
| V-11 | Every `.md` file in the repository has an uppercase name, except for the exceptions in [constitution §5.1](../../.specify/memory/CONSTITUTION.md#51-names). |

**Validator output:** one error per line in the format of [constitution §6.8](../../.specify/memory/CONSTITUTION.md#6-python-code-rules). Exit code `0` if there are no errors and `1` if there are.

---

## 10. Relationships

```mermaid
erDiagram
    PROFILE ||--|{ DRIVER : "has 14"
    PROFILE ||--o{ CONSTRAINT : "has 0..n"
    PROFILE ||--o| STACK : "uses 0..1"
    MATRIX ||--|{ ARCHITECTURE : "scores"
    ARCHITECTURE }o--o{ ARCHITECTURE : "related / evolves_to"
    STACK }o--|{ ARCHITECTURE : "idiomatic_architectures"
    REPORT ||--|| PROFILE : "is based on"
    REPORT }o--|{ ARCHITECTURE : "recommends 1 per layer"
    TEST_CASE ||--|| SCENARIO : "checks"
```
