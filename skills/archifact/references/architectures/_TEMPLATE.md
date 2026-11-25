---
id: <id>                    # Lowercase and hyphens. Save the file as <ID>.md (the id in uppercase).
name: <Name in English>     # Example: Modular monolith
layer: <layer>              # deployment, code or frontend. It matches the folder of the card.
complexity: <1-5>           # 1 = very low, 2 = low, 3 = medium, 4 = high, 5 = very high
team_size: "<min-max>"      # Range of people, in quotes. Example: "1-30"
last_reviewed: <YYYY-MM-DD> # Date when you checked the sources
sources:                    # At least 1 real URL that starts with https://
  - https://<source>
related: []                 # ids of related architecture cards, or []
evolves_to: []              # ids of the architectures this one evolves into, or []
---

# <Name in English>

## What it is
<!-- 2–3 sentences that define the architecture for a junior developer. -->

## When to use it
<!-- List of measurable conditions that refer to the drivers. Example: "D03 between 1 and 30". -->

## When to avoid it
<!-- List of measurable conditions that refer to the drivers. Example: "D03 = 1–3 and D06 < 3 months". -->

## Pros and cons
<!-- Table with 2 columns: Pros | Cons. -->

## Common mistakes
<!-- 3–5 mistakes that teams make with this architecture, one per line. -->

## Works well with
<!-- Links to other cards, with one sentence each on why they combine well. -->

## Signals to evolve
<!-- Table: measurable signal | id of the next architecture. Example: "deploys of one module block the others more than 2 times per month". -->

## Enforcing the boundaries
<!-- Table: ecosystem | tool. Example: "Python | import-linter". -->
