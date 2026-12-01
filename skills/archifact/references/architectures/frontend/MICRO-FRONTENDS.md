---
id: micro-frontends
name: Micro-frontends
layer: frontend
complexity: 5
team_size: "31-500"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/articles/micro-frontends.html
related: [feature-sliced-design, bff, microservices]
evolves_to: [feature-sliced-design]
---

# Micro-frontends

## What it is

A web frontend split into smaller applications that different teams build and deploy on their own.
A container application composes them into one product for the user, at build time or at run time.

## When to use it

- D03 = more than 30, with at least 3 teams that each own one business area of the frontend.
- The teams block each other's releases more than 2 times per month.
- D07 = more than 5 years and parts of the frontend must move to a new framework one at a time.
- D08 = more than €500: the budget covers several pipelines, deployments and monitoring.

## When to avoid it

- D03 = 1–3, 4–10 or 11–30: the operational cost is higher than the team autonomy it gives.
- D06 = less than 3 months: the container, the shared rules and the pipelines take longer to set up.
- D05 = more than 10,000 with most users on mobile networks: each micro-frontend can repeat libraries and grow the download.
- The business areas are not clear yet: wrong boundaries force changes in several applications at once.

## Pros and cons

| Pros | Cons |
|---|---|
| Each codebase is smaller and easier to understand | The user downloads more code if the micro-frontends repeat libraries |
| Each team deploys its part on its own schedule | More pipelines, deployments and monitoring to run |
| Parts can move to a new framework one at a time | Shared design, versions and rules need governance across teams |
| A failure in one part does not stop the others | Local and production environments differ more |

## Common mistakes

- Splitting by technical part (header, footer) instead of by business area.
- Sharing global state between micro-frontends instead of passing data through the URL or events.
- Each team choosing a different framework without a reason, which grows the download.
- No shared design system, so the product looks different on each page.

## Works well with

- [microservices](../deployment/MICROSERVICES.md): each team owns its micro-frontend and its services.
- [bff](BFF.md): each micro-frontend can have its own BFF.
- [feature-sliced-design](FEATURE-SLICED-DESIGN.md): it organizes the code inside each micro-frontend.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| D03 drops to 30 or fewer and 1 team owns more than 2 micro-frontends | Merge them into 1 application with `feature-sliced-design` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| JavaScript and TypeScript | ESLint `no-restricted-imports`, to block imports of the source files of another micro-frontend |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
