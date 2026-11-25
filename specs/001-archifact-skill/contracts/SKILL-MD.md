# Contract: `SKILL.md`

**Path:** `skills/archifact/SKILL.md` · **Maximum:** 250 lines · **Standard:** [Agent Skills](https://agentskills.io)

## Frontmatter

```yaml
---
name: archifact
description: >
  Recommends the right software architecture for a project and adapts it to the
  chosen framework or language (React, Next.js, Angular, Vue, Django, FastAPI,
  Spring Boot, NestJS). Returns the folder structure, the suggested technologies,
  the trade-offs and when to evolve, respecting the technologies that the user
  imposes. Use it whenever someone describes a project or app they are going to
  build and asks how to structure it, which architecture or pattern to use
  (monolith, microservices, hexagonal, clean, DDD, CQRS, MVVM, feature-sliced),
  which stack to choose or how to organize the folders, even if they do not say
  "architecture".
---
```

| Field | Mandatory | Rule |
|---|---|---|
| `name` | Yes | Exactly `archifact` |
| `description` | Yes | States what it does and when to use it. It is optimized in task T055. |

## Body

The sections go in this order and with these exact titles:

| # | Title | Contents |
|---|---|---|
| 1 | `## Purpose` | 3 sentences at most |
| 2 | `## Principles` | Principles I–VII of the constitution, each with a one-sentence reason |
| 3 | `## Workflow` | The 6 steps of [`PLAN.md` §4.1](../PLAN.md#41-workflow), each with the exact path of the file to read |
| 4 | `## Special cases` | Stack without a card, out of scope, incompatible constraints and outdated cards |
| 5 | `## Reference map` | Table: `references/` folder and when it is read |

## Rules
1. `SKILL.md` contains no knowledge about architectures or stacks; it only routes.
2. Every path it mentions exists in the repository.
3. The skill never reads more than 10 files from `references/` in one run.
