---
id: django
name: Django
language: python
kind: backend
versions: "6.1.3 (requires Python 3.12 or later)"
last_reviewed: 2026-12-01
idiomatic_architectures: [layered-monolith, modular-monolith, layered, mvc-mvvm-family]
sources:
  - https://docs.djangoproject.com/en/6.1/intro/tutorial01/
  - https://docs.djangoproject.com/en/6.1/topics/db/models/
  - https://www.django-rest-framework.org/
  - https://import-linter.readthedocs.io/en/stable/contract_types/independence/
---

# Django

## What the framework imposes

- **Decides:** one project with settings, URL routing, the MTV pattern (model, template, view), the ORM and the admin.
- **Leaves open:** how many apps the project has, whether the API uses Django REST framework, and how authentication is built beyond `django.contrib.auth`.
- `startproject` creates the project package. `startapp` creates one app. An app is a Python package that does one job.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `layered-monolith` with `layered` code |
| medium | 1–3 or 4–10 | `modular-monolith` with `layered` code in each app |
| high | 4–10 or 11–30 | `modular-monolith` with `layered` code in each app |

## Folder structure

**Modular monolith**

```text
config/                  Project package: settings, root URLs, WSGI and ASGI
├── settings.py
└── urls.py              Includes the URLconf of each app
apps/
├── bookings/            One Django app per business module
│   ├── views.py         HTTP layer: views or DRF viewsets
│   ├── services.py      Use cases: the business rules
│   ├── models.py        ORM models of this app only
│   ├── serializers.py   Request and response shapes (DRF)
│   └── urls.py          Routes of the app
└── catalog/             Another app, with the same files
manage.py
tests/                   One folder per app, with Django TestCase
```

## Equivalences

| Concept | In Django |
|---|---|
| Use case | A function in `services.py` that the view calls |
| Repository | The Django ORM. Call `Model.objects` only from `services.py` or from a small `repository.py` |
| Dependency injection | Explicit arguments. Pass a queryset or a service function into the view |
| Module interface | The functions that `services.py` exposes; other apps import only those |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| ORM | Django ORM (included) | — |
| API | Django REST framework 3.18.3 | Django templates (included) |
| Auth | `django.contrib.auth` (included) | — |
| Migrations | Django migrations (included) | — |
| Tests | Django `TestCase` (included) | — |

## Performance and optimization

- Use `select_related` for foreign keys and `prefetch_related` for reverse relations. An N+1 query loads one extra query per row.
- Paginate every list with `Paginator` or DRF pagination. Return 20 rows per page.
- Add `indexes` on fields used in `filter()` and `order_by()`.
- Do not put business rules in `save()` of a model that several apps touch. Put them in `services.py`.
- Run the production server with WSGI or ASGI. Do not use `runserver` in production.

## Enforcing the boundaries

Tool: import-linter. Rule: the apps do not import each other directly.

```toml
[[tool.importlinter.contracts]]
name = "Apps are independent"
type = "independence"
modules = ["apps.bookings", "apps.catalog"]
```

## Common mistakes

- Business rules written inside views or serializers instead of in `services.py`.
- One large `models.py` in a `core` app that every other app imports.
- An app that queries the tables of another app instead of calling its `services.py`.
- Using `runserver` behind a public URL.
