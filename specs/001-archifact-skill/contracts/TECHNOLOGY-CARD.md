# Contract: technology card

**Path:** `skills/archifact/references/technologies/<ID>.md` · **Maximum:** 150 lines · **Template:** `technologies/_TEMPLATE.md`

## Frontmatter

| Field | Type | Mandatory | Rule |
|---|---|---|---|
| `id` | text | Yes | Lowercase and hyphens. The file name is this `id` in uppercase (V-02) |
| `name` | text | Yes | Name of the area in English |
| `last_reviewed` | date | Yes | `YYYY-MM-DD` (V-03) |
| `sources` | list of URLs | Yes | At least 1 (V-04) |

## Body

| # | Title | Contents |
|---|---|---|
| 1 | `# <name>` | Title |
| 2 | `## Types` | Table: type, when to use it and 2 examples |
| 3 | `## How to choose` | Rules based on the drivers. Example: "If D09 = strong, use a relational database" |
| 4 | `## Options per stack` | Table: stack `id` → recommended library or client |
| 5 | `## Common mistakes` | 3–5 |
