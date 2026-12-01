---
id: clean-onion
name: Clean and onion architecture
layer: code
complexity: 3
team_size: "4-30"
last_reviewed: 2026-12-01
sources:
  - https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
related: [hexagonal, ddd]
evolves_to: [ddd]
---

# Clean and onion architecture

## What it is

The code is organized in concentric circles: entities, use cases, interface adapters, and frameworks and drivers.
The dependency rule says that code dependencies point only inwards: an inner circle knows nothing about an outer one.

## When to use it

- D02 = medium or high and D07 = more than 5 years: the business rules must outlive the frameworks.
- D03 = 4–10 or 11–30: a team that needs explicit, named layers to work in parallel.
- The use cases must be easy to find: each one is a class or function in its own place.

## When to avoid it

- D02 = low: 4 circles for simple CRUD code add many files without value. Use `layered`.
- D06 = less than 3 months and D03 = 1–3: the structure slows down the first version.

## Pros and cons

| Pros | Cons |
|---|---|
| The business rules do not depend on frameworks, the user interface or the database | Many layers and data mappings between them |
| Each use case is explicit and testable on its own | Steeper learning curve than `layered` |
| Unifies the ideas of hexagonal and onion architecture with named layers | Easy to over-apply to small projects |

## Common mistakes

- An inner circle imports a class from an outer one, such as an ORM model inside an entity.
- One use case per screen instead of one per business action.
- Copying the 4 circles as 4 folders without respecting the dependency rule.

## Works well with

- [hexagonal](HEXAGONAL.md): the adapters of the outer circles are the same idea.
- [ddd](DDD.md): the entities circle holds the domain model.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| Use cases of different business areas share entities with different meanings | `ddd`: split the entities into bounded contexts |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with a `layers` contract: frameworks, adapters, use cases, entities |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
