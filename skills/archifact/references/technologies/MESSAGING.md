---
id: messaging
name: Messaging
last_reviewed: 2026-12-01
sources:
  - https://docs.celeryq.dev/en/stable/django/first-steps-with-django.html
  - https://docs.nestjs.com/application/queues
  - https://docs.spring.io/spring-boot/reference/messaging/amqp.html
  - https://fastapi.tiangolo.com/tutorial/background-tasks/
  - https://www.rabbitmq.com/docs
---

# Messaging

## Types

| Type | When to use it | Examples |
|---|---|---|
| In-process tasks | Work that can die with the web process and lasts under 30 seconds | FastAPI `BackgroundTasks`, Django `transaction.on_commit` |
| Task queue | Emails, reports and retries that must survive a restart | Celery, BullMQ |
| Message broker | Several services share events with acknowledgements | RabbitMQ, Amazon SQS |
| Event log | Many consumers read the same stream in order | Apache Kafka |

A **task queue** stores jobs for workers. A **message broker** routes messages between producers and consumers.

## How to choose

- Start with in-process tasks. Add a queue only when a job must retry after a crash.
- If D10 = yes (real time), use a broker or Redis pub/sub for fan-out, not HTTP polling.
- If D03 = 1–3 and D06 = less than 3 months, use Celery or BullMQ. Do not add Kafka.
- If D09 = strong (consistency), keep the database as the source of truth. The queue is not the ledger.
- If D05 = more than 10,000, run 2 or more workers behind the same queue.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | Celery with a Redis broker (`celery[redis]`) |
| `fastapi` | Celery with a Redis broker. Use `BackgroundTasks` only for work under 30 seconds |
| `spring-boot` | `spring-boot-starter-rabbitmq` (AMQP 0.9.1) |
| `nestjs` | `@nestjs/bullmq` with Redis |
| `react`, `angular` | Not applicable: frontend only. Use the row of the backend stack |
| `nextjs`, `vue-nuxt` | Not covered yet. Use the row of the backend stack |

## Common mistakes

- Running jobs inside the HTTP request so a slow email blocks the response.
- Using FastAPI `BackgroundTasks` for work that must survive a process restart.
- Adding Kafka for a team of 1–3 with no measured consumer need.
- Treating the queue as the only copy of an order or a payment.
