---
id: state-management
name: State management
layer: frontend
complexity: 2
team_size: "1-500"
last_reviewed: 2026-12-01
sources:
  - https://tanstack.com/query/latest/docs/framework/react/guides/does-this-replace-client-state
related: [rendering-strategies, feature-sliced-design, mvc-mvvm-family]
evolves_to: [feature-sliced-design]
---

# State management

## What it is

The decision of where each piece of frontend data lives and who can change it.
It splits the data in 2 kinds: server state (copies of backend data, kept in a cache) and client state (data that only the browser has, such as the open tab or the theme).

## When to use it

- D01 = web or web + API, with more than 5 screens that read the same backend data.
- Use these rules for each piece of data:

| Data | Where it lives |
|---|---|
| Backend data (lists, details, the logged-in user) | A server-state library with a cache |
| Data of 1 component (an open menu, a form input) | The local state of that component |
| Data shared by 2 or more screens and not stored in the backend (theme, sidebar) | A small global client store |
| Data that must survive a page reload (filters, page number) | The URL |

- D10 = yes (real time): the server-state cache receives the pushed changes.
- D11 = yes (offline): the server-state cache must persist in the browser and sync later.

## When to avoid it

- A frontend with fewer than 5 screens and no shared data: the local state of each component is enough.
- A global store as the only place for all data: it copies the backend data by hand and gets out of date.

## Pros and cons

| Pros | Cons |
|---|---|
| The cache removes repeated requests and loading code in each screen | The team must learn cache keys and when data becomes stale |
| The global client store stays small: values such as the theme | 2 tools to learn instead of 1 |
| Each kind of data has one clear home | Offline sync (D11 = yes) adds conflict handling |

## Common mistakes

- Copying backend data into a global store and syncing it by hand.
- Putting every value in the global store, including the state of a single form.
- Keeping filters only in memory, so the user loses them on reload.
- Fetching the same data in several components without a shared cache.

## Works well with

- [feature-sliced-design](FEATURE-SLICED-DESIGN.md): each slice keeps its queries and stores in its `model` segment.
- [rendering-strategies](RENDERING-STRATEGIES.md): SSR can fill the server-state cache before the page reaches the browser.
- [MVC, MVP and MVVM](../code/MVC-MVVM-FAMILY.md): the view model reads from the stores, not from the network.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The frontend has more than 20 screens and the state files of different features import each other | `feature-sliced-design` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| JavaScript and TypeScript | ESLint `no-restricted-imports`, to allow the store and fetch libraries only in `model` folders |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
