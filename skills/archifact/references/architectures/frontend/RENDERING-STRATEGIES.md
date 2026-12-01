---
id: rendering-strategies
name: Rendering strategies
layer: frontend
complexity: 2
team_size: "1-500"
last_reviewed: 2026-12-01
sources:
  - https://web.dev/articles/rendering-on-the-web
  - https://nextjs.org/docs/app/guides/incremental-static-regeneration
related: [feature-sliced-design, state-management, bff]
evolves_to: [bff]
---

# Rendering strategies

## What it is

The decision of where and when the HTML of each page is built: on the server for each request (SSR), once at build time (static rendering), or in the browser with JavaScript (CSR).
Most applications mix them per route; hydration and streaming are ways to combine them.

## When to use it

- D01 = web or web + API: every web frontend must choose where its pages render.
- Choose per route, with these rules:

| Route type | Strategy |
|---|---|
| Content that changes less than once per hour (landing, blog, docs) | Static rendering, with incremental regeneration if it has more than 1,000 pages |
| Public pages that change per request and need search engines (catalog, profile) | SSR, with streaming for the parts that wait for data |
| Private screens behind a login where the user edits data on the same page (dashboard, editor) | CSR |

## When to avoid it

- D01 = API or desktop: there is no web page to render. Write "Not applicable".
- As the only structure of a frontend with more than 20 screens: it decides where pages render, not how the code is organized. Combine it with [feature-sliced-design](FEATURE-SLICED-DESIGN.md).

## Pros and cons

| Pros | Cons |
|---|---|
| Static rendering gives the fastest first byte: a CDN serves the HTML | Static rendering needs one HTML file per URL, built in advance |
| SSR shows the content before the JavaScript loads and works for search engines | SSR has a higher time to first byte and a server cost per request |
| CSR needs only static hosting and suits highly interactive screens | CSR sends more JavaScript as the app grows, and slows the response to clicks |
| Mixing strategies per route fits each page | Hydration sends the same data twice (HTML and JavaScript) |

## Common mistakes

- Using CSR for public pages that must appear in search engines.
- Using SSR for every page, including content that changes once a month.
- Loading the whole JavaScript bundle on the first page instead of splitting it per route.
- Hydrating pages that have no interaction.

## Works well with

- [feature-sliced-design](FEATURE-SLICED-DESIGN.md): it organizes the code; the rendering strategy decides where each page runs.
- [state-management](STATE-MANAGEMENT.md): a server-state library caches the data that CSR screens fetch.
- [bff](BFF.md): an SSR server can act as the backend for its own frontend.

## Signals to evolve

| Measurable signal | Next architecture |
|---|---|
| The SSR server calls more than 3 backend services per page and adds client-specific logic | `bff` |

## Enforcing the boundaries

| Ecosystem | Tool |
|---|---|
| Any | Lighthouse CI in the build, with a performance budget per page |
| Other stacks | The tool in the "Enforcing the boundaries" section of the stack card |
