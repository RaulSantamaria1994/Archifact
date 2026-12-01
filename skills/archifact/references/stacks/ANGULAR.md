---
id: angular
name: Angular
language: typescript
kind: frontend
versions: "22.3.1 (requires Node.js 22.22.3 or later)"
last_reviewed: 2026-12-01
idiomatic_architectures: [mvc-mvvm-family, state-management, feature-sliced-design]
sources:
  - https://angular.dev/style-guide
  - https://angular.dev/overview
  - https://angular.dev/guide/testing
  - https://angular.dev/reference/versions
  - https://nx.dev/features/enforce-module-boundaries
---

# Angular

## What the framework imposes

- **Decides:** TypeScript, standalone components, file-based routing with the Angular CLI, and dependency injection with `inject()`.
- **Leaves open:** how feature folders are split, the global store and which UI kit is used.
- The style guide groups files by feature area, not by type. Do not create top-level `components/` or `services/` folders.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `mvc-mvvm-family` |
| medium | 1–3 or 4–10 | `mvc-mvvm-family` with `state-management` |
| high | 4–10 or 11–30 | `feature-sliced-design` with `state-management` |

## Folder structure

**Standalone components per feature**

```text
src/
├── main.ts                    Bootstraps the application
└── app/
    ├── app.ts                 Root component
    ├── app.routes.ts          Top-level routes; each feature is a lazy route
    ├── shared/                UI kit and pipes with no business code
    └── bookings/              One folder per feature
        ├── bookings.ts        Feature component (view)
        ├── bookings.html      Template of the feature
        ├── bookings.routes.ts Routes of the feature
        └── booking-api.ts     HTTP calls of the feature only
```

## Equivalences

| Concept | In Angular |
|---|---|
| Use case | A function or injectable service in the feature folder that the component calls |
| Repository | An injectable in the feature folder that calls `HttpClient` |
| Dependency injection | `inject()`. Example: `private readonly api = inject(BookingApi)` |
| Module interface | The public routes and services of the feature folder; other features import only those |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Routing | Angular Router (included) | — |
| HTTP | `HttpClient` (included) | — |
| Client state | Angular Signals (included) | NgRx Store |
| Forms | Signal Forms (included in Angular 22) | Reactive Forms (included) |
| Tests | Vitest through the Angular CLI | — |

## Performance and optimization

- Lazy-load each feature route with `loadChildren`. The initial bundle then holds only the shell.
- Use `OnPush` change detection on every feature component. Update state through signals.
- Paginate every list. Request 20 rows per page from the API.
- Keep business rules out of templates. Move a template expression that spans more than 1 line into a `computed()`.
- Split a large feature folder when it holds more than 15 files. Create a sub-feature per user action.

## Enforcing the boundaries

Tool: Nx `enforce-module-boundaries`. Rule: a feature library imports only itself and `shared`.

```json
{
  "@nx/enforce-module-boundaries": ["error", {
    "depConstraints": [{
      "sourceTag": "scope:bookings",
      "onlyDependOnLibsWithTags": ["scope:bookings", "scope:shared"]
    }]
  }]
}
```

## Common mistakes

- Business rules written in the component class instead of in a service in the same feature folder.
- Top-level `components/`, `services/` and `models/` folders that mix every feature.
- A singleton service in `shared/` that imports a feature API.
- Eager-loading every feature in `app.routes.ts` so the first page downloads the whole app.
