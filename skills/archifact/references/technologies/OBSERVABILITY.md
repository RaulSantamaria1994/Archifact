---
id: observability
name: Observability
last_reviewed: 2026-12-01
sources:
  - https://opentelemetry.io/docs/languages/python/
  - https://docs.sentry.io/platforms/python/integrations/django/
  - https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
  - https://docs.nestjs.com/observability/opentelemetry
---

# Observability

**Observability** is the ability to see what the running system did: logs, metrics and traces.

## Types

| Type | When to use it | Examples |
|---|---|---|
| Logs | One line per request and per error | stdout JSON, Django logging |
| Metrics | Counts and latencies over time | Prometheus, Spring Boot Actuator |
| Traces | One request across services | OpenTelemetry |
| Error tracker | Stack traces grouped by fingerprint | Sentry |

A **trace** is a tree of spans for one request. A **metric** is a number sampled on a schedule.

## How to choose

- Always write structured logs to stdout. One JSON object per line.
- If D05 = 100–10,000 or more than 10,000, add metrics for request rate and latency.
- If the deployment is microservices, add OpenTelemetry traces. A monolith can start with logs.
- If D12 = audit or strict, keep logs for the retention the law names. Do not log secrets.
- Add 1 error tracker (Sentry) from the first production deploy.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | Django logging plus Sentry `sentry-sdk[django]` |
| `fastapi` | `opentelemetry-api` and `opentelemetry-sdk`, plus Sentry |
| `spring-boot` | Spring Boot Actuator (`/actuator/health`, `/actuator/metrics`) |
| `nestjs` | Nest `Logger` and OpenTelemetry |
| `nextjs` | Next.js instrumentation file plus Sentry |
| `react`, `angular` | Browser error tracker only. Use the backend row for traces |
| `vue-nuxt` | Not covered yet. Use the row of the backend stack |

## Common mistakes

- Logging passwords, tokens or full card numbers.
- Exposing `/actuator` or `/debug` on the public internet with no auth.
- Measuring only CPU while the real wait is database time.
- Shipping with no error tracker, then guessing from a user's screenshot.
