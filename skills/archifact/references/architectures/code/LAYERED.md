---
id: layered
name: Layered
layer: code
complexity: 1
team_size: "1-10"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/bliki/PresentationDomainDataLayering.html
related: [layered-monolith, mvc-mvvm-family]
evolves_to: [hexagonal, vertical-slice]
---

# Layered

## What it is

The code is split into 3 layers: presentation (user interface or API), domain (business logic) and data access.
Each layer depends only on the layer below it, so each topic can be understood and tested on its own.

## When to use it

- D02 = low or medium: the business logic fits in one domain layer.
- D03 = 1–3 or 4–10: one team knows the whole code.
- D06 = less than 3 months: it is the structure that most frameworks generate by default.

## When to avoid it

- D02 = high: the domain layer grows into one large block. Split the top level into business modules, each one layered inside.
- The business logic must be tested without a database or a framework: use `hexagonal`.

## Pros and cons

| Pros | Cons |
|---|---|
| Easy to learn: most frameworks and tutorials use it | The layers do not separate business areas |
| Each layer can be tested and replaced on its own | The domain depends on the data layer, so tests often need a database |
| Fits small teams and simple domains | In large systems each layer grows into a large block |

## Common mistakes

- Business rules inside the presentation layer (controllers, views) or inside SQL queries.
- The presentation layer calls the data layer directly and skips the domain.
- Using layers as the top-level structure of a large system instead of business modules.

## Works well with

- [layered-monolith](../deployment/LAYERED-MONOLITH.md): the same layers, deployed as one application.
- [mvc-mvvm-family](MVC-MVVM-FAMILY.md): the structure inside the presentation layer.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| Domain tests need a database in more than half of the cases | `hexagonal` |
| Most changes touch 1 feature across all 3 layers | `vertical-slice` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with a `layers` contract: presentation, then domain, then data |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
