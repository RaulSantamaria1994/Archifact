---
id: modular-monolith
name: Modular monolith
layer: deployment
complexity: 2
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/bliki/MonolithFirst.html
  - https://www.kamilgrzybek.com/blog/posts/modular-monolith-primer
related: [layered-monolith, microservices, ddd, layered, hexagonal, vertical-slice]
evolves_to: [microservices]
---

# Modular monolith

## What it is

One application that is built and deployed as a single unit, but is split inside into business modules.
Each module owns its data and exposes a small public interface. Other modules use only that interface.

## When to use it

- D03 = 1–3, 4–10 or 11–30: one team or a few teams share one deployment.
- D02 = medium or high: there are business rules that need clear boundaries.
- D05 = fewer than 100 or 100–10,000: one deployment can serve the load.
- D07 = 1–5 years or more than 5 years: the boundaries keep the code changeable over time.

## When to avoid it

- D03 = more than 30 and the teams need to deploy on different days: one deployment becomes a bottleneck.
- D05 = more than 10,000 and at least 2 parts have very different loads: those parts need to scale on their own.
- D02 = low and D07 = less than 1 year: a layered monolith is simpler (complexity 1).

## Pros and cons

| Pros | Cons |
|---|---|
| One build, one deployment and one database to operate | Every module shares the same runtime and the same release |
| Calls between modules are function calls: fast and easy to debug | A module cannot scale on its own |
| Clear module boundaries make a later split into services easier | The boundaries need a tool to stay clean |

## Common mistakes

- A module reads or writes the tables of another module instead of calling its interface.
- A shared `common` or `utils` module grows until every module depends on everything.
- The modules follow technical layers (controllers, services) instead of business capabilities (bookings, payments).
- Nobody checks the boundaries automatically, so they erode within months.

## Works well with

- [ddd](../code/DDD.md) (code layer): bounded contexts give the module boundaries.
- [layered](../code/LAYERED.md) or [hexagonal](../code/HEXAGONAL.md) (code layer): the internal structure of each module.
- [vertical-slice](../code/VERTICAL-SLICE.md) (code layer): when modules have many small, independent use cases.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| One module needs at least 3 times more instances than the rest to handle its load | `microservices`, starting with that module only |
| Teams wait for each other to deploy more than 2 times per month | `microservices`, for the modules of the waiting team |
| D03 grows to more than 30 people | `microservices` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the modules |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
