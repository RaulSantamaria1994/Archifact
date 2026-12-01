---
id: cqrs
name: CQRS
layer: code
complexity: 4
team_size: "4-100"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs
related: [event-sourcing, ddd, vertical-slice]
evolves_to: [event-sourcing]
---

# CQRS

## What it is

Command Query Responsibility Segregation: the operations that change data (commands) and the operations that read data (queries) use separate models.
Each side can then be designed, optimized and scaled for its own job.

## When to use it

- The reads and the writes have very different shapes or loads. Example: 100 reads per write.
- D02 = high, with task-based screens ("approve order") instead of plain forms.
- D03 = 4–10 or more, with people working separately on the read side and the write side.

## When to avoid it

- D02 = low: simple CRUD screens and data access are enough.
- D09 = yes (strong) and the read model is updated asynchronously: users would see old data.
- D03 = 1–3 and D06 = less than 3 months: the 2 models double the work.

## Pros and cons

| Pros | Cons |
|---|---|
| Reads and writes are optimized separately | More complexity: 2 models to keep in sync |
| The write model stays focused on business rules | With a separate read store, data is eventually consistent |
| Fits task-based user interfaces | Needs messaging between the sides when the stores are separate |

## Common mistakes

- Using CQRS for the whole system instead of only the parts that need it.
- A separate read database from day 1, without a measured need.
- Commands that also return data and act as queries.

## Works well with

- [event-sourcing](EVENT-SOURCING.md): the events update the read models.
- [ddd](DDD.md): the write side is the domain model.
- [vertical-slice](VERTICAL-SLICE.md): each command and each query is a slice.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The business needs the full history of changes, not only the current state (D12 = audit or strict) | `event-sourcing` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the commands and the queries packages |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
