---
id: bff
name: Backend for frontend (BFF)
layer: frontend
complexity: 3
team_size: "4-500"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends
related: [rendering-strategies, micro-frontends, microservices]
evolves_to: []
---

# Backend for frontend (BFF)

## What it is

A small backend service for each type of client, such as one for the web app and one for the mobile app.
Each BFF calls the shared backend services and returns the data in the shape that its client needs.

## When to use it

- At least 2 client types (for example web and mobile) need different data or flows from the same backend.
- The frontend calls more than 3 backend services to build 1 screen.
- D05 = more than 10,000 and one client type needs its own optimizations, such as smaller responses for mobile.
- D03 = 11–30 or more than 30, with one team per client type that owns its BFF.

## When to avoid it

- D01 = web with only 1 client type: one API is enough.
- All client types make the same requests: the BFFs would duplicate code.
- D03 = 1–3: one more service to deploy and run for the same people.
- A GraphQL API or an API gateway already lets each client choose its data.

## Pros and cons

| Pros | Cons |
|---|---|
| Each client receives only the data it needs, in 1 request | One more network hop adds latency to each request |
| The client team changes its BFF without waiting for other teams | Code is duplicated between BFFs |
| Changes for one client do not break the other clients | One more service per client type to deploy, run and pay for |

## Common mistakes

- Putting business rules in the BFF: it must hold only client-specific logic.
- One BFF shared by all client types: it becomes a second general-purpose API.
- A BFF owned by a different team than its client.
- Calling the backend services one after another when they can be called in parallel.

## Works well with

- [microservices](../deployment/MICROSERVICES.md): the BFF hides the services behind 1 API per client.
- [rendering-strategies](RENDERING-STRATEGIES.md): the SSR server of the web app can be its BFF.
- [micro-frontends](MICRO-FRONTENDS.md): each micro-frontend team can own its BFF.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| More than 50 % of the code is the same in all BFFs | Merge them into 1 API, or use a GraphQL API (outside this card) |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | Contract tests between each client and its BFF |
| Python | import-linter, with a forbidden contract that blocks imports of the domain packages in the BFF |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
