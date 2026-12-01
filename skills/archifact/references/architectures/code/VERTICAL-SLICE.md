---
id: vertical-slice
name: Vertical slice
layer: code
complexity: 2
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://www.jimmybogard.com/vertical-slice-architecture/
related: [cqrs, modular-monolith]
evolves_to: [ddd]
---

# Vertical slice

## What it is

The code is grouped by request or feature, not by technical layer. Each slice holds everything one request needs, from the endpoint to the data.
Slices share as little code as possible, so a new feature adds code without changing shared code.

## When to use it

- D02 = low or medium, with many independent use cases. Example: an API with 50 endpoints that share few rules.
- Most changes touch 1 feature from top to bottom.
- D03 = 1–3, 4–10 or 11–30, with a team that knows how to refactor duplicated code.

## When to avoid it

- D02 = high, with many rules shared across features: the shared rules need a domain model. Use `ddd`.
- The team has no experience refactoring: duplicated code grows without control.

## Pros and cons

| Pros | Cons |
|---|---|
| A feature lives in 1 folder: easy to find, change and delete | Code can be duplicated between slices |
| New features do not change shared code | Needs a team that refactors well |
| Each slice can use the simplest data access it needs | Shared business rules have no obvious home |

## Common mistakes

- A shared "services" layer that every slice calls, which brings back the layers.
- Copying the same business rule into several slices instead of moving it to the domain.
- Slices that call each other directly.

## Works well with

- [cqrs](CQRS.md): each slice is a command or a query.
- [modular-monolith](../deployment/MODULAR-MONOLITH.md): each module holds its own slices.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The same business rule is copied in at least 3 slices | `ddd`: move the rule to a domain model |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the slices |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
