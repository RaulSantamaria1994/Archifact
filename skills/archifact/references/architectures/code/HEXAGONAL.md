---
id: hexagonal
name: Hexagonal (ports and adapters)
layer: code
complexity: 3
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://alistair.cockburn.us/hexagonal-architecture/
related: [clean-onion, ddd, modular-monolith]
evolves_to: [ddd]
---

# Hexagonal (ports and adapters)

## What it is

The business logic sits at the center and does not know the user interface, the database or other external systems.
It talks to them through ports (interfaces that the application defines). Adapters implement the ports for each technology.

## When to use it

- D02 = medium or high: the business rules must be tested without a database, a network or a framework.
- D13 = 3–10 or more than 10: many external systems that can change or be replaced.
- D07 = more than 5 years: the technologies around the business logic will change during its lifetime.
- The same logic must be driven by different actors: users, other programs, tests or batch jobs.

## When to avoid it

- D02 = low: the ports and adapters add code without protecting any real rule. Use `layered`.
- D06 = less than 3 months and D03 = 1–3: the extra interfaces slow down the first version.

## Pros and cons

| Pros | Cons |
|---|---|
| The business logic is tested without a database or a framework | More files: 1 port and at least 1 adapter per external system |
| A database or an external service can be replaced by changing 1 adapter | The team must understand dependency inversion |
| Business logic does not leak into the user interface | Too much abstraction for simple CRUD code |

## Common mistakes

- Framework or ORM classes used inside the business logic.
- Ports that copy the API of one technology instead of describing what the application needs.
- Creating ports for things that will never change, such as a pure calculation.

## Works well with

- [clean-onion](CLEAN-ONION.md): the same idea, with named layers.
- [ddd](DDD.md): the domain model lives at the center of the hexagon.
- [modular-monolith](../deployment/MODULAR-MONOLITH.md): each module can be a hexagon.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The center holds at least 3 business areas, each with its own vocabulary | `ddd`: one hexagon per bounded context |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with a `layers` contract: adapters, then application, then domain |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
