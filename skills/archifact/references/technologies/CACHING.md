---
id: caching
name: Caching
last_reviewed: 2026-12-01
sources:
  - https://docs.djangoproject.com/en/6.1/topics/cache/
  - https://docs.nestjs.com/data/caching
  - https://docs.spring.io/spring-boot/reference/io/caching.html
  - https://redis.io/docs/latest/integrate/fastapi/
---

# Caching

A **cache** stores a computed result so the next read skips the database.

## Types

| Type | When to use it | Examples |
|---|---|---|
| In-process | One instance, data that can vanish on restart | Django locmem, NestJS in-memory `CacheModule` |
| Shared store | Several instances must see the same keys | Redis, Valkey |
| HTTP / CDN | Public pages that change less than once per hour | `Cache-Control`, a CDN |
| ORM query cache | Repeated identical queries on one request | Django `select_related`, not a second product |

## How to choose

- If D05 = fewer than 100, skip a dedicated cache until a query is measured as slow.
- If D05 = 100–10,000 or more than 10,000, add Redis and set a time to live (TTL) in seconds.
- If D09 = strong, cache reads with a TTL of 60 seconds or less and delete the key on write.
- If D10 = yes, store presence in Redis. Do not use the HTTP cache for live data.
- Give every key a TTL. A key with no TTL grows until the host runs out of memory.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | `django.core.cache.backends.redis.RedisCache` with redis-py |
| `fastapi` | redis-py (`redis`) with an explicit TTL on `SET` |
| `spring-boot` | `@EnableCaching` and `spring-boot-starter-data-redis` |
| `nestjs` | `@nestjs/cache-manager` with a Redis store (`@keyv/redis`) |
| `react`, `angular` | Not applicable: frontend only. Use the row of the backend stack |
| `nextjs`, `vue-nuxt` | HTTP cache headers and ISR. Use the backend row for Redis |

## Common mistakes

- Caching a page that shows the current user's data with a shared key.
- Leaving keys without a TTL so Redis fills the disk.
- Caching writes when D09 = strong, so two users see different totals.
- Using the in-process cache when 2 instances sit behind a load balancer.
