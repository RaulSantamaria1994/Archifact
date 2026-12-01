---
id: mvc-mvvm-family
name: MVC, MVP and MVVM
layer: code
complexity: 1
team_size: "1-30"
last_reviewed: 2026-12-01
sources:
  - https://martinfowler.com/eaaDev/uiArchs.html
related: [layered, feature-sliced-design, state-management]
evolves_to: [layered, hexagonal]
---

# MVC, MVP and MVVM

## What it is

A family of patterns that separate the user interface from the domain objects (separated presentation).
They differ in who handles the user actions: a controller (MVC), a presenter (MVP) or a view model that the view binds to (MVVM).

## When to use it

- Any application with a user interface: it is the structure that web and UI frameworks already follow.
- D02 = low or medium, as the structure of the presentation layer.
- Use the variant that the framework of the stack card uses.

## When to avoid it

- An API without a user interface: there is no view to separate. Use `layered` or `hexagonal`.
- As the only structure of a large system: it organizes the screens, not the business areas.

## Pros and cons

| Pros | Cons |
|---|---|
| The screens can change without changing the domain | The names mean different things in different frameworks |
| Most frameworks give it by default | Controllers or view models grow into large classes if business logic goes in them |
| The presentation logic can be tested without the screen | It says nothing about the business structure |

## Common mistakes

- Business rules inside controllers or view models ("fat controllers").
- Views that read the database directly.
- Mixing MVC and MVVM ideas in the same screen.

## Works well with

- [layered](LAYERED.md): MVC, MVP or MVVM organize its presentation layer.
- [feature-sliced-design](../frontend/FEATURE-SLICED-DESIGN.md) and [state-management](../frontend/STATE-MANAGEMENT.md) (frontend layer): the structure of a large frontend.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| Controllers or view models hold business rules in more than 3 screens | Move the rules to a domain layer (`layered` or `hexagonal`) |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | The tool in the "Enforcing the boundaries" section of the stack card |
