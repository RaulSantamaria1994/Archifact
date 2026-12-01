---
id: feature-sliced-design
name: Feature-sliced design
layer: frontend
complexity: 2
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://feature-sliced.design/docs/get-started/overview
related: [rendering-strategies, state-management, micro-frontends, mvc-mvvm-family]
evolves_to: [micro-frontends]
---

# Feature-sliced design

## What it is

A way to organize frontend code in standard layers: app, pages, widgets, features, entities and shared.
Each layer is split into slices by business area, and a layer imports only from the layers below it.

## When to use it

- D01 = web or web + API, for a frontend application (not a library).
- D02 = medium or high: the screens share business entities, such as a user or a booking.
- D03 = 4–10 or 11–30: several people change the same frontend.
- The current frontend structure causes trouble: files of one feature are spread over more than 3 folders.

## When to avoid it

- A frontend with fewer than 5 screens and D03 = 1–3: the 6 layers add folders with no benefit.
- A component library or design system: the methodology is for applications.
- The current structure works and the team does not report problems: the migration costs more than it gives.
- D03 = more than 30 with teams that need separate deploys: use [micro-frontends](MICRO-FRONTENDS.md).

## Pros and cons

| Pros | Cons |
|---|---|
| Everyone knows where a file goes: the layer and the slice say it | The team needs time to learn which code goes in widgets, features or entities |
| The import rule prevents cycles between features | More folders than a flat structure |
| One feature can be changed or deleted without breaking the others | The rule needs a linter; without it, the layers mix |

## Common mistakes

- Putting business logic in `shared`, which must stay free of business code.
- Importing from a layer above, such as an entity that imports a feature.
- Importing between slices of the same layer instead of moving the shared code down.
- Creating a feature for each button instead of for each user action with business value.

## Works well with

- [rendering-strategies](RENDERING-STRATEGIES.md): the pages layer maps to the routes and their rendering strategy.
- [state-management](STATE-MANAGEMENT.md): each slice keeps its state in its own `model` segment.
- [MVC, MVP and MVVM](../code/MVC-MVVM-FAMILY.md): they structure each screen inside a slice.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| D03 grows to more than 30 and teams block each other's releases more than 2 times per month | `micro-frontends` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| JavaScript and TypeScript | Steiger, the official linter of Feature-Sliced Design, or ESLint `import/no-restricted-paths` |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
