---
id: vue-nuxt
name: Nuxt
language: typescript
kind: fullstack
versions: "Nuxt 4.7.1 with Vue 3.5.46"
last_reviewed: 2026-12-01
idiomatic_architectures: [feature-sliced-design, rendering-strategies, state-management, bff]
sources:
  - https://nuxt.com/docs/4.x/getting-started/introduction
  - https://vuejs.org/guide/introduction.html
  - https://pinia.vuejs.org/
  - https://feature-sliced.design/docs/get-started/overview
  - https://github.com/feature-sliced/steiger
---

# Nuxt

## What the framework imposes

- **Decides:** Vue 3, file-based routing in `app/pages/`, auto-import of components and composables, and a Nitro server in `server/`.
- **Leaves open:** the database, authentication and whether pages use FSD layers inside `app/`.
- Nuxt 4.7.1 requires Vue 3.5.46. Nuxt 3 reached end of life on 2026-07-31.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `rendering-strategies` |
| medium | 1–3 or 4–10 | `feature-sliced-design` with `state-management` |
| high | 4–10 or 11–30 | `feature-sliced-design` with `bff` server routes |

Pick the strategy per route: `ssr: false` only for private screens that do not need search engines.

## Folder structure

**Feature-sliced design inside the Nuxt `app/` directory**

```text
app/
├── app.vue              Root component
├── pages/               FSD pages layer mapped to file-based routes
│   └── bookings/
│       └── index.vue    Route /bookings
├── widgets/             Large UI blocks reused on several pages
├── features/            User actions with business value
├── entities/            Business entities such as booking
└── shared/              UI kit and config, with no business code
server/
└── api/                 Server routes that shape data for this frontend (BFF)
public/                  Static files
nuxt.config.ts
```

## Equivalences

| Concept | In Nuxt |
|---|---|
| Use case | A composable in a feature folder that the page calls |
| Repository | `$fetch` to `server/api/`, or an ORM call inside a server route |
| Dependency injection | Auto-imported composables and `useNuxtApp()`. Pinia stores replace a global event bus |
| Module interface | The public composable of a slice; other slices import only that composable |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Routing and rendering | Nuxt pages and `routeRules` (included) | — |
| Client state | Pinia 3.0.2 | Vue `ref` in a composable |
| ORM | Prisma 7.10.1 in `server/` | Drizzle ORM 0.45.4 |
| Auth | Better Auth 1.7.29 | — |
| Tests | Vitest 5.1.2 | — |

## Performance and optimization

- Set `routeRules` so public content is prerendered or has `swr: 3600`. Private routes stay dynamic.
- Call the database only from `server/api/` or from `server/` utilities. Do not import the ORM in a Vue component.
- Keep Pinia for client-only UI state. Load server data with `useFetch` or `useAsyncData`.
- Paginate every list. Return 20 rows per page from the server route.
- Put shared types used by both `app/` and `server/` in the Nuxt `shared/` directory.

## Enforcing the boundaries

Tool: Steiger 0.10.0, the Feature-Sliced Design linter. Rule: a layer imports only from layers below it.

```bash
npx steiger ./app
```

## Common mistakes

- Business rules written in `.vue` page files instead of in a feature composable.
- Importing a Pinia store that belongs to one slice from another slice on the same layer.
- Calling the database from a Vue component instead of from `server/api/`.
- Using `ssr: false` on public pages that must appear in search engines.
