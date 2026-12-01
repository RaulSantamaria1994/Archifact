---
id: layered-monolith
name: Layered monolith
layer: deployment
complexity: 1
team_size: "1-10"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier
  - https://martinfowler.com/bliki/MonolithFirst.html
related: [modular-monolith, layered, mvc-mvvm-family]
evolves_to: [modular-monolith]
---

# Layered monolith

## What it is

One application that is built and deployed as a single unit, split into technical layers: presentation, business logic and data access.
Each layer calls only the layer below it.

## When to use it

- D02 = low: the application mostly creates, reads, updates and deletes data.
- D03 = 1–3 or 4–10: one small team works on all the code.
- D06 = less than 3 months: the first version must ship soon.
- D05 = fewer than 100 or 100–10,000: one deployment serves the load.

## When to avoid it

- D02 = high: business rules spread across the layers and become hard to change. Use a modular monolith.
- D03 = 11–30 or more than 30: several teams change the same layers and block each other.
- D07 = more than 5 years and D02 = medium or high: without business boundaries the code erodes over time.

## Pros and cons

| Pros | Cons |
|---|---|
| The simplest structure to learn, build and deploy | The layers do not separate business areas |
| One build, one deployment and one database | A middle layer that only passes data adds code without value |
| Easy to test from end to end | All the features ship in the same release |

## Common mistakes

- The business logic leaks into the presentation layer or into the database queries.
- A layer skips the layer below it and calls the data layer directly.
- The middle layer only copies data between the other 2 layers and adds no rules.

## Works well with

- [modular-monolith](MODULAR-MONOLITH.md): the next step when business areas appear.
- [layered](../code/LAYERED.md) (code layer): the same layers, inside the code.
- [mvc-mvvm-family](../code/MVC-MVVM-FAMILY.md) (code layer): the structure of the presentation layer.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| D02 moves from low to medium: at least 3 business areas with their own rules | `modular-monolith` |
| More than 2 teams change the same layer in the same week | `modular-monolith` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with a `layers` contract (presentation → business → data) |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
