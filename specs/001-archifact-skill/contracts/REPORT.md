# Contract: output report

Final answer of the skill. The template lives in `skills/archifact/references/workflow/3-REPORT.md`.
**Maximum:** 300 lines.

## Sections

They always go in this order and with these titles.

| # | Title | Contents | Requirement |
|---|---|---|---|
| 1 | `## Recommendation` | 3 lines: the architecture of each layer and the stack, with the reason for the stack | FR-014, FR-024 |
| 2 | `## Project profile` | Table D01–D14: driver, value and origin (`user` or `assumed`) | FR-002 |
| 3 | `## Assumptions` | List of the assumed values, or "None" | FR-004 |
| 4 | `## Architecture per layer` | For each layer: the chosen architecture, the 3 drivers that weighed the most and its complexity (1–5) | FR-008 |
| 5 | `## Scores` | Table with the top 3 of each layer and their score | FR-008 |
| 6 | `## Discarded alternatives` | Each one with its reason in one sentence | FR-009 |
| 7 | `## Folder structure` | Tree with a one-line comment per folder | FR-010 |
| 8 | `## Technologies` | Table: need, technology, label (`[IMPOSED]` or `[SUGGESTED]`) and alternative | FR-013 |
| 9 | `## Enforcing the architecture` | The tool and 1 example rule | FR-010 |
| 10 | `## Performance` | 3 to 5 guidelines taken from the stack card | FR-010 |
| 11 | `## Evolution` | Table: measurable signal and next architecture | FR-016 |
| 12 | `## Risks and warnings` | Conflicts with constraints, outdated cards and out-of-scope topics, or "None" | FR-006, FR-017 |
| 13 | `## Diagram` | Mermaid: C4 context and containers | — |
| 14 | `## Terms used` | Each technical term of the report, with a one-line definition | FR-015 |
| 15 | `## ADR` | Only if the user asks for it, filled in from `assets/ADR-TEMPLATE.md` | FR-018 |

## Rules
1. The report follows the writing rules of [constitution §4](../../../.specify/memory/CONSTITUTION.md#4-writing-rules).
2. If the product has no web interface (D01 = API), the frontend layer appears as "Not applicable".
3. The whole report is written in the user's language, including the section titles, which are translated from this table.
