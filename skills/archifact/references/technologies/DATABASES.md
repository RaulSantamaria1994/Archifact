---
id: databases
name: Databases
last_reviewed: 2026-12-01
sources:
  - https://www.postgresql.org/docs/
  - https://www.mongodb.com/docs/manual/
  - https://fastapi.tiangolo.com/tutorial/sql-databases/
  - https://docs.nestjs.com/data/overview
  - https://spring.io/projects/spring-data-jpa
---

# Databases

## Types

| Type | When to use it | Examples |
|---|---|---|
| Relational | Structured data, relations and transactions (D09 = strong) | PostgreSQL, MySQL |
| Document | Data that is read and written as whole documents, with a flexible schema | MongoDB, CouchDB |
| Key-value | Cache, sessions and presence for real time (D10 = yes) | Redis, Valkey |
| Search | Full-text search and filters over large text collections | OpenSearch, Elasticsearch |
| Vector | Similarity search over embeddings | pgvector (a PostgreSQL extension), Qdrant |

## How to choose

- Start with 1 relational database. Add a second database only when a driver below needs it.
- If D09 = strong (consistency), use a relational database.
- If D12 = audit or strict, use a relational database and keep a history table of the changes.
- If D10 = yes (real time), add a key-value store for presence and short-lived data, next to the main database.
- If D14 = more than 1 TB, plan partitioning and archiving from the first version.
- Use a document database only when the data has no relations and D09 = no (eventual).

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `fastapi` | SQLModel, built on SQLAlchemy |
| `django` | The Django ORM, included in Django |
| `spring-boot` | Spring Data JPA |
| `nestjs` | `@nestjs/typeorm`; alternatives: Drizzle, MikroORM, Sequelize, and `@nestjs/mongoose` for MongoDB |
| `react`, `angular` | Not applicable: frontend only. Use the row of the backend stack |
| `nextjs`, `vue-nuxt` | Not covered yet. Use the row of the backend stack |

## Common mistakes

- Choosing a document database for data with many relations, such as orders, customers and products.
- Running 2 or more databases from the first version without a measured need.
- Changing the schema by hand instead of with versioned migrations.
- Filtering by columns that have no index.
- Storing files or images inside the database instead of in object storage.
