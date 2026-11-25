---
id: modular-monolith
name: Modular monolith
layer: deployment
complexity: 2
team_size: "1-30"
last_reviewed: 2026-11-25
sources:
  - https://martinfowler.com/bliki/MonolithFirst.html
related: []
evolves_to: []
---

# Modular monolith

## What it is
A single application split into isolated business modules.

## When to use it
- D03 between 1 and 30.

## When to avoid it
- D03 = more than 30 and at least 2 parts with different loads.

## Pros and cons
| Pros | Cons |
|---|---|
| One deploy | One shared runtime |

## Common mistakes
- Modules that read the tables of other modules.

## Works well with
- No other card in this fixture.

## Signals to evolve
| Signal | Next architecture |
|---|---|
| One module needs to scale alone | microservices |

## Enforcing the boundaries
| Ecosystem | Tool |
|---|---|
| Python | import-linter |
