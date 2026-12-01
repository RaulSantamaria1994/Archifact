---
id: fictitious
name: Fictitious
language: python
kind: backend
versions: "0.0.0"
last_reviewed: 2026-12-01
idiomatic_architectures: [modular-monolith, layered]
sources:
  - https://example.com/fictitious
---

# Fictitious

## What the framework imposes

- **Decides:** HTTP routing with `fictitious.Router`, one module folder per business area, and JSON request bodies.
- **Leaves open:** the database, authentication and how modules talk to each other.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `layered-monolith` with `layered` code |
| medium | 1–3 or 4–10 | `modular-monolith` with `layered` code in each module |

## Folder structure

**Modular monolith**

```text
fictitious_app/
├── main.py                 Creates the Fictitious app and mounts each module router
├── settings.py             App settings loaded at startup
└── modules/
    ├── bookings/           One folder per business module
    │   ├── router.py       HTTP routes of the module
    │   ├── service.py      Use cases: the business rules
    │   └── store.py        Data access of the module only
    └── users/              Another module, with the same files
tests/                      One folder per module
```

## Equivalences

| Concept | In Fictitious |
|---|---|
| Use case | A function in `service.py` that the router calls |
| Repository | Functions in `store.py` that read and write data |
| Dependency injection | `fictitious.inject()`. Example: `StoreDep` gives each request its store |
| Module interface | The functions that `service.py` exposes; other modules import only those |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| Validation | FictitiousSchema 0.0.0 | FictitiousCheck 0.0.0 |
| Data access | FictitiousStore 0.0.0 | FictitiousDB 0.0.0 |
| Tests | pytest with `FictitiousClient` | unittest with `FictitiousClient` |

## Performance and optimization

- Create one Fictitious app for the process, and one store per request.
- Paginate every list with `offset` and `limit`. Example: return 20 rows per page.
- Index the columns used in filters.
- Cache GET responses for 60 seconds when the data changes less than once per minute.

## Enforcing the boundaries

Tool: `fictitious lint`. Rule: modules do not import each other directly.

```text
[modules]
independent = ["fictitious_app.modules.bookings", "fictitious_app.modules.users"]
```

## Common mistakes

- Business rules written inside `router.py` instead of in `service.py`.
- One large `store.py` shared by all the modules.
- A module that imports the `store.py` of another module.
