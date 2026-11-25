---
id: <id>                    # Lowercase and hyphens. Save the file as <ID>.md (the id in uppercase).
name: <Official name>       # Official name of the framework. Example: FastAPI
language: <language>        # Main language in lowercase. Example: python, typescript, java
kind: <kind>                # frontend, backend or fullstack
versions: "<version>"       # Stable version checked in the official documentation on the review date
last_reviewed: <YYYY-MM-DD> # Date when you checked the sources
idiomatic_architectures: [<architecture-id>]  # ids of existing architecture cards
sources:                    # At least 1 real URL; the first one is the official documentation
  - https://<official documentation>
---

# <Official name>

## What the framework imposes
<!-- What the framework decides for you (structure, conventions) and what it leaves open. -->

## Which architecture to use
<!-- Table: D02 value | D03 value | recommended architecture id. Example: "low | 1-3 | layered". -->

## Folder structure
<!-- One tree per idiomatic architecture, in a ```text block, with a one-line comment per folder. -->

## Equivalences
<!-- Table: concept | how it is done in this stack. Concepts: use case, repository, dependency injection. -->

## Libraries per need
<!-- Table: need | recommended | alternative. Check each library in its official documentation. -->

## Performance and optimization
<!-- 3–5 frequent performance problems in this stack and how to avoid them. Example: N+1 queries. -->

## Enforcing the boundaries
<!-- The tool that checks the dependencies between folders, and 1 example rule. -->

## Common mistakes
<!-- 3–5 mistakes that teams make with this stack, one per line. -->
