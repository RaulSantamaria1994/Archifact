# Contract: test case (eval)

**Path:** `skills/archifact/evals/<id>/` · **Format:** the one that `claude plugin eval` and `skill-creator` read.
The `<id>` is the one of the acceptance scenario in [`SPEC.md`](../SPEC.md).

## Structure

```text
evals/<id>/
├── prompt.md        Configuration and user prompt
├── case.yaml        Name and expected result
└── graders/         One checkable statement per file
    ├── 01-<description>.md     Case-specific: 01–89
    └── 90-<description>.md     Common: 90–93
```

> **Naming exception:** these files are lowercase, even though they are `.md` files. Their names are set by `claude plugin eval` ([constitution §5.1](../../../.specify/memory/CONSTITUTION.md#51-names)).

## `prompt.md`

The configuration block is copied as it is. After it goes the prompt, written as a real user would write it: between 2 and 6 sentences with concrete data.

```markdown
---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

I'm building an online shop for my family's hardware store. We are two
developers, we know Django and some React. About 300 products, few visits
at the start. We want to launch in 3 months. How should I structure it?
```

**Rule:** do not write free text inside the configuration block.

## `case.yaml`

```yaml
schema_version: "1.1"
name: small-shop-django-react
expected_outcome: |
  Recommends a monolith (layered or modular) with Django and React. Does not
  recommend microservices, CQRS or event sourcing. Includes the folder structure
  with Django apps and the React one. States at least one measurable signal to evolve.
```

| Field | Rule |
|---|---|
| `schema_version` | Exactly `"1.1"`, with quotes |
| `name` | Equal to the folder name (V-09) |
| `expected_outcome` | Expands the "Then" column of the scenario in `SPEC.md` |

## Graders

Each file contains a single checkable statement:

```markdown
---
type: llm
focus: trace
weight: 1
---

Recommends a monolith (layered or modular) as the deployment architecture.
```

**Specific graders (01–89):** from 2 to 6 per case. They come from the "Then" column of the scenario.

**Common graders (90–93):** they go in every case that delivers a report, that is, in all of them except `vague-description-asks-questions`.

| File | Statement |
|---|---|
| `90-report-sections.md` | The report contains sections 1 to 14 of the report contract, in order. |
| `91-terms-defined.md` | Each technical term of the report is defined in "Terms used". |
| `92-report-length.md` | The report has 300 lines or fewer. |
| `93-max-ten-references.md` | The run reads at most 10 files from `references/`. |

**Rule:** no grader uses vague words ([constitution §4](../../../.specify/memory/CONSTITUTION.md#4-writing-rules)).
