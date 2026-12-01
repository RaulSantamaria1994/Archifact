---
id: fastapi
name: FastAPI
language: python
kind: backend
versions: "0.165.0 (requires Python 3.11 or later)"
last_reviewed: 2026-12-01
idiomatic_architectures: [layered-monolith, modular-monolith, layered, hexagonal]
sources:
  - https://fastapi.tiangolo.com/tutorial/bigger-applications/
  - https://fastapi.tiangolo.com/tutorial/sql-databases/
  - https://fastapi.tiangolo.com/async/
  - https://fastapi.tiangolo.com/tutorial/testing/
  - https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
  - https://import-linter.readthedocs.io/en/stable/contract_types/independence/
---

# FastAPI

## What the framework imposes

- **Decides:** routing with path operations, request validation with Pydantic, dependency injection with `Depends()`, and the OpenAPI documentation.
- **Leaves open:** the folder structure, the database, the ORM and how authentication is built.
- The official "Bigger Applications" guide splits the routes with `APIRouter` and joins them with `app.include_router()`.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `layered-monolith` with `layered` code |
| medium | 1–3 or 4–10 | `modular-monolith` with `layered` code in each module |
| high | 4–10 or 11–30 | `modular-monolith` with `hexagonal` code in each module |

## Folder structure

**Modular monolith**

```text
app/
├── main.py              Creates the FastAPI app and includes the router of each module
├── core/                Settings, database engine and the session dependency
└── modules/
    ├── bookings/        One folder per business module
    │   ├── router.py    APIRouter with the path operations of the module
    │   ├── service.py   Use cases: the business rules
    │   ├── repository.py Database access of the module only
    │   ├── models.py    SQLModel table models of the module
    │   └── schemas.py   Request and response models
    └── classes/         Another module, with the same files
tests/                   One folder per module, with pytest and TestClient
```

## Equivalences

| Concept | In FastAPI |
|---|---|
| Use case | A function in `service.py` that the router calls |
| Repository | Functions in `repository.py` that receive the database `Session` |
| Dependency injection | `Depends()`. Example: the `SessionDep` dependency gives each request its own `Session` |
| Module interface | The functions that `service.py` exposes; other modules import only those |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Validation | Pydantic (included in FastAPI) | — |
| ORM | SQLModel 0.0.50 (built on SQLAlchemy and Pydantic) | SQLAlchemy 2.1.9 |
| Database migrations | Alembic 1.20.1 | — |
| JWT tokens | PyJWT 2.15.1 | — |
| Password hashing | pwdlib 0.4.2 with Argon2 | — |
| Tests | pytest with `TestClient` (needs httpx 0.29.0) | — |

## Performance and optimization

- Use `async def` only with async libraries. A blocking call inside `async def` blocks the whole server.
- Write a path operation that does blocking I/O as a plain `def`: FastAPI runs it in a threadpool.
- Create one database `engine` for the whole app, and one `Session` per request through a dependency.
- Paginate every list with `offset` and `limit`. Example: return 20 rows per page.
- Index the columns used in filters with `Field(index=True)`.
- Cache GET responses. Name the cache (Redis) and a time to live in seconds. Example: 60 seconds for forecasts.
- Run several FastAPI instances behind a load balancer when D05 is more than 10,000.

## Enforcing the boundaries

Tool: import-linter. Rule: the modules do not import each other directly.

```toml
[[tool.importlinter.contracts]]
name = "Modules are independent"
type = "independence"
modules = ["app.modules.bookings", "app.modules.classes"]
```

## Common mistakes

- Business rules written inside the path operation functions instead of in `service.py`.
- A blocking call, such as a synchronous HTTP client, inside an `async def` path operation.
- One large `models.py` shared by all the modules.
- A module that imports the `repository.py` of another module.
