# Decision matrix

Read this file in step 2 of the decision algorithm in [`2-DECISION.md`](2-DECISION.md).
It gives the fit of each architecture for each driver value.

## Contents

1. [How to read it](#how-to-read-it)
2. [Decision matrix](#decision-matrix): [Deployment](#deployment), [Code](#code) and [Frontend](#frontend)

## How to read it

- **Fit:** 0 = does not fit, 1 = fits with effort, 2 = fits, 3 = ideal fit.
- **Row:** use the row `<ID> = <value>` of each profile value. Leave out the text in brackets.
  - Example: the profile value `medium (flows with states)` uses the row `D02 = medium`.
- **D04** has no rows: it is not scored.
- **Source of each value:** a 0 matches a condition of "When to avoid it" in the card. A 3 matches a condition of "When to use it".
- **Frontend:** the layer applies only to D01 = web or web + API. The rows `D01 = API` and `D01 = desktop` are 0.

## Decision matrix

### Deployment

| Driver value | layered-monolith | modular-monolith | microservices | serverless | event-driven | microkernel | pipes-and-filters |
|---|---|---|---|---|---|---|---|
| D01 = web | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| D01 = API | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| D01 = web + API | 2 | 2 | 2 | 2 | 2 | 2 | 1 |
| D01 = desktop | 2 | 2 | 1 | 1 | 1 | 2 | 1 |
| D02 = low | 3 | 2 | 1 | 2 | 1 | 0 | 2 |
| D02 = medium | 1 | 3 | 2 | 2 | 2 | 3 | 2 |
| D02 = high | 0 | 3 | 3 | 1 | 2 | 3 | 2 |
| D03 = 1–3 | 3 | 3 | 0 | 2 | 1 | 2 | 2 |
| D03 = 4–10 | 2 | 3 | 0 | 2 | 2 | 2 | 2 |
| D03 = 11–30 | 0 | 3 | 2 | 1 | 2 | 2 | 2 |
| D03 = more than 30 | 0 | 0 | 3 | 1 | 2 | 1 | 2 |
| D05 = fewer than 100 | 3 | 3 | 1 | 2 | 1 | 2 | 2 |
| D05 = 100–10,000 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| D05 = more than 10,000 | 1 | 1 | 3 | 1 | 3 | 0 | 2 |
| D06 = less than 3 months | 3 | 2 | 0 | 2 | 1 | 1 | 2 |
| D06 = 3–12 months | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D06 = more than 12 months | 1 | 2 | 2 | 2 | 2 | 2 | 2 |
| D07 = less than 1 year | 2 | 1 | 1 | 2 | 1 | 1 | 2 |
| D07 = 1–5 years | 2 | 3 | 2 | 2 | 2 | 2 | 2 |
| D07 = more than 5 years | 1 | 3 | 2 | 1 | 2 | 2 | 2 |
| D08 = less than €50 | 2 | 2 | 1 | 3 | 1 | 2 | 1 |
| D08 = €50–500 | 2 | 2 | 1 | 2 | 2 | 2 | 2 |
| D08 = more than €500 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| D09 = yes | 2 | 2 | 1 | 2 | 0 | 2 | 1 |
| D09 = no | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D10 = yes | 1 | 1 | 2 | 1 | 3 | 1 | 1 |
| D10 = no | 2 | 2 | 2 | 2 | 1 | 2 | 2 |
| D11 = yes | 2 | 2 | 1 | 1 | 2 | 2 | 2 |
| D11 = no | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D12 = none | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D12 = audit | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D12 = strict | 2 | 2 | 1 | 1 | 2 | 2 | 2 |
| D13 = 0–2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D13 = 3–10 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D13 = more than 10 | 1 | 2 | 2 | 2 | 2 | 2 | 2 |
| D14 = less than 10 GB | 2 | 2 | 2 | 2 | 2 | 2 | 1 |
| D14 = 10 GB–1 TB | 2 | 2 | 2 | 2 | 2 | 2 | 3 |
| D14 = more than 1 TB | 1 | 1 | 2 | 1 | 3 | 1 | 3 |

### Code

| Driver value | layered | hexagonal | clean-onion | ddd | vertical-slice | cqrs | event-sourcing | mvc-mvvm-family |
|---|---|---|---|---|---|---|---|---|
| D01 = web | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 3 |
| D01 = API | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 0 |
| D01 = web + API | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| D01 = desktop | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 3 |
| D02 = low | 3 | 0 | 0 | 0 | 3 | 0 | 1 | 3 |
| D02 = medium | 3 | 3 | 2 | 1 | 3 | 1 | 1 | 2 |
| D02 = high | 0 | 3 | 3 | 3 | 0 | 3 | 2 | 1 |
| D03 = 1–3 | 3 | 1 | 1 | 1 | 3 | 1 | 1 | 2 |
| D03 = 4–10 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| D03 = 11–30 | 2 | 2 | 3 | 3 | 3 | 2 | 1 | 1 |
| D03 = more than 30 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 1 |
| D05 = fewer than 100 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| D05 = 100–10,000 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D05 = more than 10,000 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 |
| D06 = less than 3 months | 3 | 1 | 1 | 1 | 2 | 1 | 1 | 2 |
| D06 = 3–12 months | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D06 = more than 12 months | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D07 = less than 1 year | 2 | 1 | 1 | 1 | 2 | 1 | 0 | 2 |
| D07 = 1–5 years | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D07 = more than 5 years | 1 | 3 | 3 | 2 | 2 | 2 | 2 | 1 |
| D08 = less than €50 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D08 = €50–500 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D08 = more than €500 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D09 = yes | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| D09 = no | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D10 = yes | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| D10 = no | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D11 = yes | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D11 = no | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D12 = none | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| D12 = audit | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| D12 = strict | 1 | 2 | 2 | 2 | 1 | 2 | 3 | 1 |
| D13 = 0–2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D13 = 3–10 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
| D13 = more than 10 | 1 | 3 | 2 | 2 | 1 | 2 | 2 | 1 |
| D14 = less than 10 GB | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D14 = 10 GB–1 TB | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| D14 = more than 1 TB | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

### Frontend

| Driver value | rendering-strategies | feature-sliced-design | state-management | micro-frontends | bff |
|---|---|---|---|---|---|
| D01 = web | 3 | 3 | 3 | 1 | 0 |
| D01 = API | 0 | 0 | 0 | 0 | 0 |
| D01 = web + API | 3 | 3 | 3 | 1 | 1 |
| D01 = desktop | 0 | 0 | 0 | 0 | 0 |
| D02 = low | 2 | 1 | 2 | 1 | 1 |
| D02 = medium | 2 | 3 | 2 | 1 | 1 |
| D02 = high | 2 | 3 | 2 | 2 | 2 |
| D03 = 1–3 | 2 | 1 | 2 | 0 | 0 |
| D03 = 4–10 | 2 | 3 | 2 | 0 | 1 |
| D03 = 11–30 | 2 | 3 | 2 | 0 | 3 |
| D03 = more than 30 | 2 | 1 | 2 | 3 | 3 |
| D05 = fewer than 100 | 2 | 2 | 2 | 1 | 1 |
| D05 = 100–10,000 | 2 | 2 | 2 | 1 | 2 |
| D05 = more than 10,000 | 2 | 2 | 2 | 1 | 3 |
| D06 = less than 3 months | 2 | 2 | 2 | 0 | 1 |
| D06 = 3–12 months | 2 | 2 | 2 | 1 | 2 |
| D06 = more than 12 months | 2 | 2 | 2 | 2 | 2 |
| D07 = less than 1 year | 2 | 1 | 2 | 1 | 1 |
| D07 = 1–5 years | 2 | 2 | 2 | 1 | 2 |
| D07 = more than 5 years | 2 | 2 | 2 | 3 | 2 |
| D08 = less than €50 | 2 | 2 | 2 | 1 | 1 |
| D08 = €50–500 | 2 | 2 | 2 | 1 | 2 |
| D08 = more than €500 | 2 | 2 | 2 | 3 | 2 |
| D09 = yes | 2 | 2 | 2 | 2 | 2 |
| D09 = no | 2 | 2 | 2 | 2 | 2 |
| D10 = yes | 2 | 2 | 3 | 1 | 2 |
| D10 = no | 2 | 2 | 2 | 2 | 2 |
| D11 = yes | 2 | 2 | 3 | 1 | 1 |
| D11 = no | 2 | 2 | 2 | 2 | 2 |
| D12 = none | 2 | 2 | 2 | 2 | 2 |
| D12 = audit | 2 | 2 | 2 | 2 | 2 |
| D12 = strict | 2 | 2 | 2 | 2 | 2 |
| D13 = 0–2 | 2 | 2 | 2 | 2 | 1 |
| D13 = 3–10 | 2 | 2 | 2 | 2 | 2 |
| D13 = more than 10 | 2 | 2 | 2 | 2 | 2 |
| D14 = less than 10 GB | 2 | 2 | 2 | 2 | 2 |
| D14 = 10 GB–1 TB | 2 | 2 | 2 | 2 | 2 |
| D14 = more than 1 TB | 2 | 2 | 2 | 2 | 2 |
