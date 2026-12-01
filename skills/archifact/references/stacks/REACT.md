---
id: react
name: React
language: javascript
kind: frontend
versions: "19.3.1"
last_reviewed: 2026-12-01
idiomatic_architectures: [feature-sliced-design, state-management, rendering-strategies, mvc-mvvm-family]
sources:
  - https://react.dev/learn
  - https://react.dev/versions
  - https://feature-sliced.design/docs/get-started/overview
  - https://reactrouter.com/
  - https://tanstack.com/query/latest
  - https://github.com/feature-sliced/steiger
---

# React

## What the framework imposes

- **Decides:** UI as components, state with hooks, and rendering in the browser by default.
- **Leaves open:** the bundler, the router, data fetching, the folder structure and how authentication is built.
- React 19.3.1 is a library. It does not create routes, a server or a project layout on its own.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `rendering-strategies` (client-side) with `mvc-mvvm-family` |
| medium | 1–3 or 4–10 | `feature-sliced-design` with `state-management` |
| high | 4–10 or 11–30 | `feature-sliced-design` with `state-management` |

## Folder structure

**Feature-sliced design**

```text
src/
├── app/                 Providers, routing and global styles
├── pages/               One slice per route
│   └── bookings/
│       └── ui/          Page layout of the bookings route
├── widgets/             Large UI blocks reused on several pages
├── features/            User actions with business value
│   └── create-booking/  Create-booking form and its API calls
├── entities/            Business entities such as booking or user
└── shared/              UI kit, API client and config, with no business code
```

## Equivalences

| Concept | In React |
|---|---|
| Use case | A function in a feature `model` or `api` segment that the UI calls |
| Repository | Fetch functions in `shared/api` or in the feature `api` segment |
| Dependency injection | React context or props. Keep business data out of context when a store fits |
| Module interface | The public `index.ts` of a slice; other slices import only that file |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Bundler | Vite 8.4.0 | — |
| Routing | React Router 8.5.3 | — |
| Server state | TanStack Query 5.107.1 | — |
| Client state | Zustand 5.1.0 | — |
| Tests | Vitest 5.1.2 | — |

## Performance and optimization

- Split the bundle per route with `React.lazy` and `Suspense`. Load only the code of the current page.
- Store server data in TanStack Query, not in Zustand. Zustand is for client-only UI state.
- Memoize a component with `memo` only after the Profiler shows wasted renders of that component.
- Paginate every list. Fetch 20 rows per page, not the full collection.
- Keep public pages that must rank in search engines out of a pure client-rendered app. Use `nextjs` for those.

## Enforcing the boundaries

Tool: Steiger 0.10.0, the Feature-Sliced Design linter. Rule: a layer imports only from layers below it.

```bash
npx steiger ./src
```

## Common mistakes

- Business rules written inside component files instead of in a feature `model` or `api` segment.
- One global store that holds server data, form state and UI flags together.
- Importing a slice from another slice on the same layer instead of moving the shared code down.
- Fetching the same list from several components with no shared cache.
