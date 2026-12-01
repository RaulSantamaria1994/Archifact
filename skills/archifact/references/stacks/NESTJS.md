---
id: nestjs
name: NestJS
language: typescript
kind: backend
versions: "12.6.3 (requires Node.js 20.19 or later)"
last_reviewed: 2026-12-01
idiomatic_architectures: [modular-monolith, ddd, hexagonal, layered]
sources:
  - https://docs.nestjs.com/modules
  - https://docs.nestjs.com/faq/versions
  - https://docs.nestjs.com/techniques/database
  - https://github.com/sverweij/dependency-cruiser
---

# NestJS

## What the framework imposes

- **Decides:** TypeScript, a root module, feature modules with `@Module()`, controllers, providers and dependency injection.
- **Leaves open:** the ORM, authentication and whether a module follows DDD inside its folder.
- A module encapsulates its providers. Other modules use a provider only when that module lists it in `exports`.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `layered-monolith` with `layered` code |
| medium | 1–3 or 4–10 | `modular-monolith` with `layered` code in each module |
| high | 4–10 or 11–30 | `modular-monolith` with `ddd` in each module |

## Folder structure

**Modular monolith**

```text
src/
├── main.ts                      Bootstraps NestFactory
├── app.module.ts                Root module; imports each feature module
├── bookings/                    One folder per business module
│   ├── bookings.module.ts       Controllers, providers and exports of the module
│   ├── bookings.controller.ts   HTTP adapter
│   ├── bookings.service.ts      Use cases: the public providers of the module
│   └── bookings.entity.ts       Persistence model of the module only
└── catalog/                     Another module, with the same files
```

## Equivalences

| Concept | In NestJS |
|---|---|
| Use case | A `@Injectable()` service in the feature module that the controller calls |
| Repository | A TypeORM repository injected in the service, or a Prisma client wrapped in a provider |
| Dependency injection | Constructor injection. Example: `constructor(private readonly bookings: BookingsService)` |
| Module interface | The providers listed in `exports` of `bookings.module.ts`; other modules import `BookingsModule` |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| ORM | `@nestjs/typeorm` 12.0.3 | Prisma 7.10.1 |
| Auth | `@nestjs/jwt` 12.0.5 | — |
| Validation | `ValidationPipe` with class-validator (included in the Nest docs) | — |
| Tests | `@nestjs/testing` with Jest (included in a new Nest project) | — |

## Performance and optimization

- Use `relations` or QueryBuilder joins for associations the use case always needs. Avoid N+1 selects.
- Paginate every list. Return 20 rows per page from the service.
- Do not mark a module `@Global()` to skip `imports`. Global modules hide the real dependencies.
- Keep each feature module's entity inside that module. Do not share one `entities/` folder across modules.
- Run the app with Fastify (`@nestjs/platform-fastify`) when a measured load test shows Express is the limit.

## Enforcing the boundaries

Tool: dependency-cruiser 18.9.0. Rule: `bookings` must not import files from inside `catalog`.

```json
{
  "forbidden": [{
    "name": "modules-are-independent",
    "from": { "path": "^src/bookings" },
    "to": { "path": "^src/catalog" }
  }]
}
```

## Common mistakes

- Business rules written inside controllers instead of in the module service.
- Registering the same service in several modules, which creates one instance per module.
- A `common` module that exports everything so every feature imports `CommonModule`.
- Importing another module's entity or repository instead of calling its exported service.
