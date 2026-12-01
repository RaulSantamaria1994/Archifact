---
id: ddd
name: Domain-driven design
layer: code
complexity: 4
team_size: "4-500"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/bliki/BoundedContext.html
related: [modular-monolith, microservices, hexagonal]
evolves_to: [cqrs]
---

# Domain-driven design

## What it is

The code models the business with the language of the business experts.
A large domain is split into bounded contexts: each context has its own model and its own vocabulary, with explicit relations between contexts.

## When to use it

- D02 = high: many business rules that change, or several subdomains.
- D03 = 4–10 or more: several people or teams work on different parts of the domain.
- The same word means different things in different parts of the business. Example: "customer" in sales and in support.

## When to avoid it

- D02 = low: there is little business logic to model.
- No access to business experts: the model cannot be checked against the real business.
- D06 = less than 3 months and D03 = 1–3: the modeling work does not fit the deadline.

## Pros and cons

| Pros | Cons |
|---|---|
| The code speaks the language of the business | Needs time with business experts |
| Bounded contexts give clear module and service boundaries | High learning curve: contexts, aggregates, entities, value objects |
| Each context can change without breaking the others | Too heavy for simple domains |

## Common mistakes

- One single model for the whole system instead of bounded contexts.
- Using the tactical patterns (aggregates, repositories) without talking to business experts.
- Bounded contexts that share database tables.

## Works well with

- [modular-monolith](../deployment/MODULAR-MONOLITH.md): 1 module per bounded context.
- [microservices](../deployment/MICROSERVICES.md): 1 service per bounded context, once the boundaries are stable.
- [hexagonal](HEXAGONAL.md): the domain model of each context sits at the center.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The reads of a context need data shapes that the domain model cannot serve without slow queries | `cqrs` in that context |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the bounded contexts |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
