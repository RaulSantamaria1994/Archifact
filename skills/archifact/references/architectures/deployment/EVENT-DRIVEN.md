---
id: event-driven
name: Event-driven
layer: deployment
complexity: 4
team_size: "4-100"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven
related: [microservices, serverless, pipes-and-filters]
evolves_to: [modular-monolith]
---

# Event-driven

## What it is

Components communicate by publishing events ("an order was paid") to a broker. Other components subscribe and react to them.
The producer does not know the consumers, so new consumers can be added without changing it.

## When to use it

- D10 = yes: changes must reach other parts or users in real time.
- Several parts of the system must react to the same event. Example: an order updates stock, invoices and notifications.
- D05 = more than 10,000 or D14 = more than 1 TB: a high volume of events, such as IoT data.
- Producers and consumers must scale and fail independently.

## When to avoid it

- D09 = yes (strong): the user must see the result of a change immediately and consistently.
- D03 = 1–3 and D06 = less than 3 months: the broker, retries and tracing take time to set up.
- The flow is a simple request and response: events add steps without value.

## Pros and cons

| Pros | Cons |
|---|---|
| Producers and consumers are decoupled | Consistency is eventual, not immediate |
| New consumers are added without changing the producer | Delivery guarantees, order and duplicates must be handled |
| Scales well with high volumes of events | Hard to follow a flow across components without tracing |

## Common mistakes

- Using events for flows that need an immediate answer.
- Consumers that are not idempotent: a repeated event creates a duplicate.
- No schema version for the events, so a change in one producer breaks its consumers.
- No dead-letter queue: failed events are lost.

## Works well with

- [microservices](MICROSERVICES.md): services communicate with events.
- [serverless](SERVERLESS.md): functions react to events.
- [pipes-and-filters](PIPES-AND-FILTERS.md): each filter consumes and publishes events.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| Most flows need an immediate answer and the events only add delay | `modular-monolith` with direct calls |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | A versioned schema per event type; consumers depend on the schema, not on the producer code |
| Inside each component | The tool in the "Enforcing the boundaries" section of the stack card |
