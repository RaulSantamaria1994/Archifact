---
id: pipes-and-filters
name: Pipes and filters
layer: deployment
complexity: 2
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters
related: [event-driven, serverless]
evolves_to: [event-driven]
---

# Pipes and filters

## What it is

A chain of steps (filters) that each transform data and pass it to the next step through a pipe.
Each filter has one responsibility and a defined input and output, so filters can be reordered, replaced or reused.

## When to use it

- The work can be split into steps with clear inputs and outputs. Example: import, clean, enrich and store data.
- Different steps need to scale on their own: one slow step can run in more instances.
- Steps must be added, replaced or reordered without rewriting the rest.
- D14 = 10 GB–1 TB or more than 1 TB: large batches of data are processed step by step.

## When to avoid it

- The application needs a synchronous request and an immediate response.
- The work needs 1 atomic transaction across all the steps.
- Passing the data between steps costs more than the processing itself.

## Pros and cons

| Pros | Cons |
|---|---|
| Each step is simple and can be tested on its own | Separately deployed steps add connections and deployments to manage |
| Steps can be reordered, replaced or reused | Messages can finish out of order with retries and parallel steps |
| A slow step can scale without scaling the others | Large payloads add transfer cost between steps |

## Common mistakes

- Filters that are not idempotent: a retried message is processed twice.
- No backpressure: a fast step floods a slow one.
- No place to set aside messages that keep failing.
- Filters that share state instead of passing it in the message.

## Works well with

- [event-driven](EVENT-DRIVEN.md): the pipes can be event streams.
- [serverless](SERVERLESS.md): each filter can be a function.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| At least 2 other parts of the system need the results of intermediate steps | `event-driven`: publish each step result as an event |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the filters |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
