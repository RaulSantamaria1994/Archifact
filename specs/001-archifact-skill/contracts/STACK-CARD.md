# Contract: stack card

**Path:** `skills/archifact/references/stacks/<ID>.md` · **Maximum:** 200 lines · **Template:** `stacks/_TEMPLATE.md`

## Frontmatter

| Field | Type | Mandatory | Rule |
|---|---|---|---|
| `id` | text | Yes | Lowercase and hyphens. The file name is this `id` in uppercase (V-02) |
| `name` | text | Yes | Official name of the framework |
| `language` | text | Yes | Main language in lowercase: `python`, `typescript`, `java` |
| `kind` | text | Yes | `frontend`, `backend` or `fullstack` |
| `versions` | text | Yes | Stable version checked in the official documentation on the review date |
| `last_reviewed` | date | Yes | `YYYY-MM-DD` (V-03) |
| `idiomatic_architectures` | list of ids | Yes | Existing ids (V-05) |
| `sources` | list of URLs | Yes | At least 1; the first one is the official documentation (V-04) |

## Body

| # | Title | Contents |
|---|---|---|
| 1 | `# <name>` | Title |
| 2 | `## What the framework imposes` | What the framework decides and what it leaves open |
| 3 | `## Which architecture to use` | Table: values of D02 and D03 → recommended architecture |
| 4 | `## Folder structure` | One tree per idiomatic architecture, with a comment per folder |
| 5 | `## Equivalences` | Table: concept (use case, repository, dependency injection) → how it is done in this stack |
| 6 | `## Libraries per need` | Table: need, recommended, alternative |
| 7 | `## Performance and optimization` | 3–5 frequent problems and how to avoid them |
| 8 | `## Enforcing the boundaries` | Tool and 1 example rule |
| 9 | `## Common mistakes` | 3–5 |

## Content rule
The AI **MUST NOT** write versions or libraries from memory. It checks them in the official documentation and cites it in `sources`.
