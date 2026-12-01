---
id: event-sourcing
name: Event sourcing
layer: code
complexity: 5
team_size: "4-100"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing
related: [cqrs, event-driven]
evolves_to: [cqrs]
---

# Event sourcing

## What it is

The state of the data is not stored directly. Every change is stored as an event in an append-only log, and the current state is rebuilt from those events.
The log keeps the full history: the system can replay it, audit it or rebuild a past state.

## When to use it

- D12 = audit or strict: the business needs a full and trustworthy history of every change.
- The history itself has value. Example: a ledger, where each movement must be kept.
- Conflicting updates to the same data must be avoided.
- Combine it with `cqrs` when eventual consistency is acceptable for the read models.

## When to avoid it

- Plain CRUD without a need for audit, replay or history.
- D07 = less than 1 year: prototypes and MVPs.
- D09 = yes (strong) with real-time views of the data.
- Mostly static data, such as catalogs or lookup tables.
- The team has no experience with event-driven systems.

## Pros and cons

| Pros | Cons |
|---|---|
| Full audit log of every change, by design | The highest complexity of the code architectures |
| Past states can be rebuilt by replaying events | Events must be versioned and can never be deleted |
| Writes are only appends, with few update conflicts | Querying the current state needs read models (`cqrs`) |

## Common mistakes

- Using it for the whole system instead of only the part that needs the history.
- Events that describe data changes ("row updated") instead of business facts ("order paid").
- No plan for personal data: a log that is never deleted can conflict with privacy laws.
- No snapshots, so rebuilding a long-lived entity reads thousands of events.

## Works well with

- [cqrs](CQRS.md): events update the read models.
- [event-driven](../deployment/EVENT-DRIVEN.md): the stored events can also be published.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| Nobody uses the history in 6 months and the events only add work | Store the state directly; keep `cqrs` only if the reads need it |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | The event store accepts only appends: no update or delete of stored events |
| Inside each component | The tool in the "Enforcing the boundaries" section of the stack card |
