---
id: nextjs
name: Next.js
language: typescript
kind: fullstack
versions: "16.4.6 (requires React 19)"
last_reviewed: 2026-12-01
idiomatic_architectures: [rendering-strategies, bff, feature-sliced-design, layered-monolith]
sources:
  - https://nextjs.org/docs/app/getting-started/project-structure
  - https://nextjs.org/docs/app/guides/incremental-static-regeneration
  - https://nextjs.org/docs
  - https://better-auth.com/docs
  - https://github.com/sverweij/dependency-cruiser
---

# Next.js

## What the framework imposes

- **Decides:** file-based routing in `app/`, React Server Components as the default, and rendering per route.
- **Leaves open:** the database, authentication and how the code outside `page.tsx` and `route.ts` is split.
- A folder is a URL segment. A `page.tsx` or `route.ts` file makes that segment public. `(group)` folders do not appear in the URL.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `rendering-strategies` |
| medium | 1–3 or 4–10 | `rendering-strategies` with `bff` route handlers |
| high | 4–10 or 11–30 | `rendering-strategies` with `feature-sliced-design` |

Pick the strategy per route: static or ISR for public content, SSR or Server Components for private screens.

## Folder structure

**Rendering strategies with a BFF**

```text
app/
├── layout.tsx           Root layout for every route
├── (marketing)/         Public content; omitted from the URL
│   └── recipes/
│       └── [slug]/
│           └── page.tsx Static or ISR recipe page
├── (app)/               Private area behind login
│   └── meals/
│       └── page.tsx     Server Component that loads the user's meals
├── api/                 Route handlers that shape data for this frontend (BFF)
│   └── meals/
│       └── route.ts     GET and POST for meals
└── _lib/                Non-routable helpers shared by several routes
public/                  Static files
```

## Equivalences

| Concept | In Next.js |
|---|---|
| Use case | A function in `app/_lib` or in a Server Component that the page calls |
| Repository | Prisma Client, or `fetch` to an external API, called from a Server Component or `route.ts` |
| Dependency injection | Server Components receive `params` and `searchParams`. Pass data down as props |
| Module interface | Route handlers under `app/api/` that other apps call; pages import `_lib`, not other pages |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Routing and rendering | App Router (included in Next.js) | Pages Router (included) |
| ORM | Prisma 7.10.1 | Drizzle ORM 0.45.4 |
| Auth | Better Auth 1.7.29 | next-auth 4.24.15 |
| Client state | TanStack Query 5.107.1 | — |
| Tests | Vitest 5.1.2 | — |

## Performance and optimization

- Render public pages that change less than once per hour as static or ISR. Example: regenerate a recipe page every 3600 seconds.
- Render private screens as Server Components or SSR. Do not ship their data in a static HTML file.
- Fetch data in Server Components. Do not add `"use client"` to a page that only displays data.
- Split client JavaScript per route. A client component in the root layout loads on every page.
- Cache `fetch` on the server. Pass `{ next: { revalidate: 3600 } }` for data that can be 1 hour old.

## Enforcing the boundaries

Tool: dependency-cruiser 18.9.0. Rule: `(app)` must not import files from `(marketing)`.

```json
{
  "forbidden": [{
    "name": "app-does-not-import-marketing",
    "from": { "path": "^app/\\(app\\)" },
    "to": { "path": "^app/\\(marketing\\)" }
  }]
}
```

## Common mistakes

- Marking a page `"use client"` so it can fetch data, instead of fetching in a Server Component.
- Using SSR for content that changes once a week.
- Putting database calls in a Client Component.
- Sharing one root layout that loads a large client bundle for every route, public and private.
