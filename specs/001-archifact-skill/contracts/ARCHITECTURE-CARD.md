# Contract: architecture card

**Path:** `skills/archifact/references/architectures/<layer>/<ID>.md` · **Maximum:** 120 lines · **Template:** `architectures/_TEMPLATE.md`

## Frontmatter

| Field | Type | Mandatory | Rule |
|---|---|---|---|
| `id` | text | Yes | Lowercase and hyphens. The file name is this `id` in uppercase (V-02) |
| `name` | text | Yes | Name in English |
| `layer` | text | Yes | `deployment`, `code` or `frontend`; it matches the folder |
| `complexity` | integer | Yes | 1–5 |
| `team_size` | text | Yes | Range of people, for example `"1-30"` |
| `last_reviewed` | date | Yes | `YYYY-MM-DD` (V-03) |
| `sources` | list of URLs | Yes | At least 1 (V-04) |
| `related` | list of ids | Yes | Existing ids, or `[]` (V-05) |
| `evolves_to` | list of ids | Yes | Existing ids, or `[]` (V-05) |

## Body

| # | Title | Contents |
|---|---|---|
| 1 | `# <name>` | Title |
| 2 | `## What it is` | 2–3 sentences |
| 3 | `## When to use it` | List of measurable conditions, referring to the drivers. Example: "D03 between 1 and 30" |
| 4 | `## When to avoid it` | List of measurable conditions |
| 5 | `## Pros and cons` | 2-column table |
| 6 | `## Common mistakes` | 3–5 |
| 7 | `## Works well with` | Links to other cards |
| 8 | `## Signals to evolve` | Table: measurable signal → `id` of the next architecture |
| 9 | `## Enforcing the boundaries` | Table: ecosystem → tool |

## Frontmatter example

```yaml
---
id: modular-monolith
name: Modular monolith
layer: deployment
complexity: 2
team_size: "1-30"
last_reviewed: 2026-11-25
sources:
  - https://<source checked>   # a real URL; the template does not accept this text
related: [layered-monolith, microservices, ddd]
evolves_to: [microservices]
---
```
