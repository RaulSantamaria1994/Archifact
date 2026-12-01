# Report

Read this file in step 6 of `SKILL.md`. It defines the report that you deliver to the user.

## Rules

1. Write the whole report in the user's language, including the section titles. Translate the titles of the template below.
2. Keep the 15 sections in this order. Write section 15 only if the user asks for an ADR.
3. Keep the report at 300 lines or fewer.
4. Write sentences of 25 words or fewer, with concrete numbers. Do not use vague words such as "maybe" or "usually".
5. Define every technical term of the report in "Terms used".
6. If the product has no web interface (D01 = API), write "Not applicable" for the frontend layer.
7. If D05 = more than 10,000, "Performance" names a cache for responses (a technology or a time to live) and horizontal scaling: several instances behind a load balancer.
8. In "Technologies", every row names an alternative that is not the chosen technology. Do not write "—" or leave that cell empty.

## Template

```markdown
## Recommendation
<3 lines: the architecture of each layer, and the stack with the reason for the stack.>

## Project profile
<Table D01–D14: driver, value and origin (user or assumed).>

## Assumptions
<One line per assumed value, or "None".>

## Architecture per layer
<For each layer: the chosen architecture, the 3 drivers that weighed the most and its complexity (1–5).>

## Scores
<Table with the top 3 architectures of each layer and their score.>

## Discarded alternatives
<One line per discarded architecture, with its reason in one sentence.>

## Folder structure
<Tree of the stack, with a one-line comment per folder.>

## Technologies
<Table: need | technology | [IMPOSED] or [SUGGESTED] | alternative that is not the chosen one.>

## Enforcing the architecture
<The tool that checks the boundaries, and 1 example rule.>

## Performance
<3 to 5 guidelines taken from the stack card.>

## Evolution
<Table: measurable signal | next architecture.>

## Risks and warnings
<Conflicts with constraints, outdated cards and out-of-scope topics, or "None".>

## Diagram
<Mermaid diagram: context (the system and its users) and containers (the parts that are deployed).>

## Terms used
<One line per technical term of the report: term and definition.>

## ADR
<Only if the user asks for it. Fill in assets/ADR-TEMPLATE.md.>
```

## Example

A short report for the gym booking app of `1-INTERVIEW.md`. The scores are illustrative: the real ones come from the decision matrix.

```markdown
## Recommendation
Deployment: modular monolith. Code: layered. Frontend: feature-sliced design.
Stack: Vue for the frontend and NestJS for the backend, because the team knows them.

## Project profile
| Driver | Value | Origin |
|---|---|---|
| D01 Product type | web + API | user |
| D02 Domain complexity | medium | user |
| D03 Team size | 4–10 | user |
| … | … | … |
| D14 Data volume | less than 10 GB | assumed |

## Assumptions
- D07 Expected lifetime: 1–5 years.
- D08 Infrastructure budget: less than €50 per month.
- D09 Consistency: strong.

## Architecture per layer
- Deployment, modular monolith (complexity 2): D03 = 4–10, D05 = 100–10,000, D06 = 3–12 months.
- Code, layered (complexity 1): D02 = medium, D03 = 4–10, D06 = 3–12 months.
- Frontend, feature-sliced design (complexity 2): D01 = web + API, D03 = 4–10, D02 = medium.

## Scores
| Layer | 1st | 2nd | 3rd |
|---|---|---|---|
| Deployment | modular-monolith 52 | layered-monolith 44 | serverless 31 |
| Code | layered 47 | hexagonal 44 | vertical-slice 42 |
| Frontend | feature-sliced-design 41 | state-management 39 | bff 25 |

## Discarded alternatives
- Microservices: a team of 4–10 people cannot run and deploy many services in 4 months.

## Folder structure
backend/src/modules/bookings/   Booking rules and endpoints
backend/src/modules/classes/    Timetable of the gyms
frontend/src/features/booking/  Booking screens

## Technologies
| Need | Technology | Label | Alternative |
|---|---|---|---|
| Frontend | Vue | [SUGGESTED] | React |
| Backend | NestJS | [SUGGESTED] | FastAPI |
| Database | PostgreSQL | [SUGGESTED] | MySQL |

## Enforcing the architecture
dependency-cruiser. Rule: `modules/bookings` must not import files from inside `modules/classes`.

## Performance
- Paginate the class lists: 20 classes per page.
- Index the bookings by class and date.

## Evolution
| Signal | Next architecture |
|---|---|
| More than 10,000 concurrent users | microservices for the bookings module |

## Risks and warnings
None.

## Diagram
flowchart LR
  member[Member] --> web[Vue web app]
  staff[Staff] --> web
  web --> api[NestJS API]
  api --> db[(PostgreSQL)]
  api --> stripe[Stripe]

## Terms used
- Modular monolith: one application split into business modules with clear boundaries.
- Layered: code split into presentation, business and data layers.
- Feature-sliced design: frontend code grouped by feature, not by file type.
```
