---
id: fastapi
name: FastAPI
language: python
kind: backend
versions: "0.165.0"
last_reviewed: 2026-11-25
idiomatic_architectures: [modular-monolith]
sources:
  - https://fastapi.tiangolo.com/
---

# FastAPI

## What the framework imposes
Routing and validation. The folder structure is free.

## Which architecture to use
| D02 | D03 | Architecture |
|---|---|---|
| low | 1-3 | modular-monolith |

## Folder structure
```text
app/
└── modules/      One folder per business module
```

## Equivalences
| Concept | In FastAPI |
|---|---|
| Dependency injection | `Depends` |

## Libraries per need
| Need | Recommended | Alternative |
|---|---|---|
| Validation | Pydantic | attrs |

## Performance and optimization
- Use async database drivers for I/O-bound endpoints.

## Enforcing the boundaries
import-linter, with one contract per module.

## Common mistakes
- Business logic inside the route functions.
