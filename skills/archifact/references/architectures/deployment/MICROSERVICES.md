---
id: microservices
name: Microservices
layer: deployment
complexity: 5
team_size: "31-500"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices
  - https://martinfowler.com/bliki/MicroservicePremium.html
related: [modular-monolith, event-driven, serverless, ddd]
evolves_to: [modular-monolith]
---

# Microservices

## What it is

A system split into small services that are built, deployed and scaled separately.
Each service owns one business capability and its own data, and talks to the others over the network.

## When to use it

- D03 = more than 30: several teams need to deploy on their own schedule.
- D05 = more than 10,000 and at least 2 parts have very different loads: those parts must scale on their own.
- D02 = high with clear business boundaries that are already known and stable.
- D08 = more than €500: the budget covers several deployments, monitoring and automation.

## When to avoid it

- D03 = 1–3 or 4–10: a small team pays the cost of many services without gaining independence.
- D06 = less than 3 months: the automation that the services need takes time to build.
- D09 = yes (strong) across business areas: transactions that span services are hard to keep consistent.
- The business boundaries are not clear yet: a wrong split is expensive to undo. Start with a modular monolith.

## Pros and cons

| Pros | Cons |
|---|---|
| Teams deploy and scale their service on their own | High complexity: network calls, failures and versioning between services |
| A failure in one service does not stop the others | Data consistency across services is eventual, not immediate |
| Each service can use the technology that fits it best | Needs automated deployment, monitoring and a skilled team |

## Common mistakes

- Starting with microservices before the business boundaries are known.
- Services that share one database, so they cannot change or deploy on their own.
- Long chains of synchronous calls: one slow service slows down the whole request.
- No central logs and traces, so nobody can follow a request across services.

## Works well with

- [event-driven](EVENT-DRIVEN.md): services communicate with events instead of direct calls.
- [modular-monolith](MODULAR-MONOLITH.md): the usual starting point; services are extracted from its modules.
- [ddd](../code/DDD.md) (code layer): bounded contexts give the service boundaries.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| More than half of the changes need to modify 2 or more services at the same time | `modular-monolith`: join those services |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | 1 repository or package and 1 database per service; no service reads the database of another |
| Inside each service | The tool in the "Enforcing the boundaries" section of the stack card |
