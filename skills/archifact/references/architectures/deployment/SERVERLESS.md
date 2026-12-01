---
id: serverless
name: Serverless
layer: deployment
complexity: 3
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/articles/serverless.html
related: [microservices, event-driven]
evolves_to: [microservices, modular-monolith]
---

# Serverless

## What it is

The backend runs as functions that a cloud provider starts on demand, when an event or a request arrives (Functions as a Service).
The provider manages the servers and scales the functions automatically; you pay only for the time they run.

## When to use it

- The load is irregular, with peaks and long quiet periods: you do not pay for idle servers.
- D08 = less than €50 and D05 = fewer than 100: the free or low tiers cover the load.
- Small tasks triggered by events: a file upload, a scheduled job, a webhook.
- D03 = 1–3 or 4–10 and nobody in the team wants to manage servers.

## When to avoid it

- Each request must answer in a stable, low time: a function that starts cold adds latency.
- Long-running work: each function has a maximum run time per call.
- A `provider` constraint that forbids a specific cloud: the functions depend on that provider.
- The code needs local state between requests: the state must live outside the function.

## Pros and cons

| Pros | Cons |
|---|---|
| No servers to manage; scaling is automatic | Cold starts add latency to the first request |
| Pay only for the time the functions run | Lock-in to the provider and its services |
| Fast to ship small features | Integration tests are hard: a local machine cannot copy the cloud |

## Common mistakes

- Putting a whole application into one big function.
- Keeping state in memory between calls instead of in a database or cache.
- Long chains of functions that call each other synchronously.
- No limit on concurrency, so a peak overloads the database.

## Works well with

- [event-driven](EVENT-DRIVEN.md): functions react to events.
- [microservices](MICROSERVICES.md): a service can be built from several functions.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The monthly bill of the functions is higher than the cost of always-on servers for the same load | `modular-monolith` on servers or containers |
| Cold starts break the response time target in more than 1 % of the requests | `microservices` on containers |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | 1 function per task, with its own permissions; shared code lives in a separate package |
| Inside each function | The tool in the "Enforcing the boundaries" section of the stack card |
