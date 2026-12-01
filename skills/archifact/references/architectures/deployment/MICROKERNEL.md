---
id: microkernel
name: Microkernel
layer: deployment
complexity: 3
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://www.oreilly.com/library/view/software-architecture-patterns/9781491971437/ch03.html
related: [modular-monolith, hexagonal]
evolves_to: [microservices]
---

# Microkernel

## What it is

A minimal core system plus plug-in modules that add features. Also called the plug-in architecture.
The core defines how plug-ins connect; each plug-in is independent of the others.

## When to use it

- A product that customers or third parties extend with their own features. Example: an editor, a CMS or a rules engine.
- Features that change often and must not touch the core.
- D02 = medium or high, with many variants of the same process. Example: one tax rule per country.

## When to avoid it

- D02 = low: there is nothing to extend, and the plug-in contract adds work without value.
- The features depend on each other a lot: plug-ins must stay independent.
- D05 = more than 10,000 and the plug-ins need to scale separately: one process cannot do it.

## Pros and cons

| Pros | Cons |
|---|---|
| New features are added as plug-ins without changing the core | The plug-in contract is hard to change once others use it |
| Plug-ins are isolated: one can be removed without affecting the rest | The core must be designed carefully from the start |
| The core stays small and stable | All the plug-ins run in the same process and scale together |

## Common mistakes

- Putting business features into the core instead of into plug-ins.
- Plug-ins that call each other directly instead of going through the core.
- No version for the plug-in contract, so a core change breaks every plug-in.

## Works well with

- [modular-monolith](MODULAR-MONOLITH.md): each plug-in is a module with a clear boundary.
- [hexagonal](../code/HEXAGONAL.md) (code layer): the plug-in contract works as a port.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| A plug-in needs its own deployments or at least 3 times more resources than the core | `microservices`, starting with that plug-in |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Python | import-linter, with an `independence` contract between the plug-ins |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
