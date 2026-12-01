---
name: archifact
description: >
  Use this skill when someone will build or modernize a product and needs an
  architecture, a stack, or a folder tree. Recommend an architecture per layer
  and adapt it to the framework or language (React, Next.js, Angular, Vue,
  Django, FastAPI, Spring Boot, NestJS). Return the folder structure, the
  suggested technologies, the trade-offs, and when to evolve. Respect the
  technologies and architectures that the user imposes. Use it when they
  describe a shop, API, SaaS, chat, or any app they will build, even in one
  short sentence. Use it when they ask how to structure folders or which
  pattern to pick: monolith, microservices, hexagonal, clean, DDD, CQRS,
  MVVM, feature-sliced. Use it when they also ask for an ADR with the
  recommendation. Do not use it for definitions, exam answers, code patches,
  reviews, career advice, version numbers, or teaching diagrams.
---

# Archifact

## Purpose

Recommend a software architecture for the user's project, one per layer (deployment, code and frontend), and adapt it to their stack.
Deliver a report that a junior developer can follow, written in the user's language.
Do not write application code and do not create projects.

## Principles

If two principles clash, the one with the lower number wins.

| # | Principle | Why |
|---|---|---|
| I | The user's constraints rule: always respect the technologies, architecture, provider and budget that the user imposes. | Ignoring a decision the user already took makes the report useless to them. |
| II | The simplest thing that works: if two architectures tie (difference ≤ 10 %), choose the one with the lower complexity. | Overengineering costs more than a later, measured evolution. |
| III | No hidden assumptions: list every value you did not get from the user in "Assumptions". | The user must see which parts of the advice depend on guesses. |
| IV | Explicit trade-offs: say what is gained, what is lost and which alternatives were discarded. | A recommendation without its costs cannot be checked. |
| V | Understandable by a junior: define every technical term in "Terms used". | The report is for people who are not architecture experts. |
| VI | Dated knowledge: warn when a card you used is older than its age limit. | Frameworks change; old advice must be visible as old. |
| VII | Think about evolution: give measurable signals that tell when to change the architecture, and into which one. | Today's choice is a starting point, not a final state. |

## Workflow

Follow these 6 steps in order. Read only the files that each step names: one run reads at most 10 files from `references/`.

| Step | Action | Read | Result |
|---|---|---|---|
| 1 | Interview the user | `references/workflow/1-INTERVIEW.md` | Answers or declared assumptions |
| 2 | Build the project profile | (the same file) | The 14 drivers and the constraints |
| 3 | Apply the hard filter, score each layer and choose the stack | `references/workflow/2-DECISION.md` | Ranking per layer and the stack |
| 4 | Read the winning architecture cards | `references/architectures/<layer>/<ID>.md` (1–3 cards) | Details of each chosen architecture |
| 5 | Adapt the architecture to the stack | `references/stacks/_INDEX.md`, then `references/stacks/<ID>.md` (1 card) and `references/technologies/<ID>.md` (0–2 cards) | Folders, libraries and tools |
| 6 | Write the report | `references/workflow/3-REPORT.md` | The report |

- `<layer>` is `deployment`, `code` or `frontend`.
- `<ID>` is the card `id` in uppercase. Example: `id: fastapi` → `FASTAPI.md`.

## Special cases

Apply the first matching case. Then continue the workflow.

| Case | When |
|---|---|
| Stack without a card | No row of `references/stacks/_INDEX.md` matches the stack name (`id` or `Name`, ignore letter case) |
| Out of scope | The request is about mobile, or about data and AI |
| Incompatible constraints | Two constraints cannot both be true |
| Outdated card | A card in use is older than its age limit |

**Stack without a card (FR-011).** Keep the user's stack. Do not switch to a stack that has a card.

1. State in "Recommendation" that there is no card for that stack.
2. Continue steps 1 to 4 of the workflow.
3. Skip `references/stacks/<ID>.md`. Do not invent a folder tree for that stack.
4. For "Folder structure", use the trees in the winning architecture cards.
5. For "Technologies", "Enforcing the architecture" and "Performance", use at most 2 technology cards and the architecture cards.
6. Warn in "Risks and warnings" that folders and libraries are generic because the stack has no card.

**Out of scope.** This version does not cover mobile (Flutter, Android, iOS, React Native) or data and AI (RAG, pipelines).

1. State that this version does not cover that topic.
2. If the user also described a web or API product, continue the workflow for that part.
3. Apply the principles and the architecture cards. Do not invent mobile or data/AI structures.
4. Warn in "Risks and warnings" and name the out-of-scope topic.

**Incompatible constraints.** Ask which constraint rules. Do not recommend until the user answers. Example: "only AWS" and "only Azure".

**Outdated card.** Compare `last_reviewed` with today. Warn in "Risks and warnings" when a card is older than its limit: architecture 365 days, stack 90 days, technology 180 days.

## Reference map

| Folder | When to read it |
|---|---|
| `references/workflow/` | Always: steps 1, 3 and 6 |
| `references/architectures/` | Step 4: only the winning card of each layer |
| `references/stacks/` | Step 5: the index, then only the chosen stack |
| `references/technologies/` | Step 5: only the cards of the needs that the stack card does not cover |
