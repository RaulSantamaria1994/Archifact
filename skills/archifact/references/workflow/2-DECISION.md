# Decision

Read this file in step 3 of `SKILL.md`. It turns the project profile into one architecture per layer and a stack.

## Layers

Choose one architecture for each layer:

| Layer | When it applies |
|---|---|
| `deployment` | Always |
| `code` | Always |
| `frontend` | Only if D01 is `web` or `web + API`. Otherwise write "Not applicable" in the report. |

## Decision algorithm

Apply these steps to each layer, in order.

**Before step 1: incompatible constraints (FR-005).** Check the constraints of the profile in pairs. If 2 constraints cannot both be true, do not score. Follow the case "Incompatible constraints" of `SKILL.md`: ask which constraint rules, and wait for the answer.

| Constraint | Incompatible with |
|---|---|
| `provider: only AWS` | `provider: only Azure` |
| `imposed-technology: Spring Boot` | `forbidden-technology: Java` |
| `imposed-architecture: serverless` | `provider: own servers only` |

1. **Hard filter.** Discard every architecture that breaks a constraint of the profile.
   - Example: with the constraint `provider: own servers only`, discard `serverless`.
   - If the filter discards every architecture of a layer, the constraints are incompatible. Ask as described before step 1.
2. **Fit.** For each scored driver, read the fit (0–3) of each remaining architecture in [`2B-DECISION-MATRIX.md`](2B-DECISION-MATRIX.md). Use the row `<ID> = <value>` of the profile value.
   - Example: for D03 = 4–10, read the row `D03 = 4–10`.
3. **Weight.** Give each scored driver a weight:
   - 3 if the user marked it as a priority;
   - 2 if it is critical (D01, D02, D03, D05 and D06);
   - 1 in any other case.
4. **Score.** For each architecture, add `weight × fit` over the 13 scored drivers. D04 is not scored.
5. **Tie-break.** If the difference between the 2 highest scores is 10 % of the higher one or less, choose the architecture with the lower complexity (see `## Complexity`).
   - If both have the same complexity, keep the one with the higher score.
   - If the scores are also equal, choose the one listed first in `## Complexity`.
6. **Imposed architecture.** If an `imposed-architecture` constraint names an architecture of this layer, use it, even if another one scores more.
   - Write the scores of steps 1 to 5 in "Scores", unchanged.
   - Write the winner of step 5 in "Discarded alternatives", with its score.
   - Write in "Recommendation" that the architecture was chosen because the user imposed it.
   - Write in "Risks and warnings" the cost of the imposed architecture: each driver where its fit is 0 or 1.

**Example (deployment layer, 3 drivers to keep it short)**

| Driver = value | Weight | `modular-monolith` | `microservices` |
|---|---|---|---|
| D03 = 1–3 | 2 | 3 × 2 = 6 | 0 × 2 = 0 |
| D05 = fewer than 100 | 2 | 3 × 2 = 6 | 1 × 2 = 2 |
| D06 = less than 3 months | 2 | 3 × 2 = 6 | 0 × 2 = 0 |
| **Score** | | **18** | **2** |

The difference is 16, more than 10 % of 18 (1.8). There is no tie: `modular-monolith` wins.

**Imposed architecture example:** 1 developer imposes `microservices` (D01 = web + API, D02 = medium, D03 = 1–3, D05 = 100–10,000, D06 = 3–12 months, the rest by default).
- Steps 1 to 5: `modular-monolith` scores 43 and `microservices` scores 30.
- Step 6: use `microservices`. Write `modular-monolith` (43) in "Discarded alternatives".
- "Risks and warnings": `microservices` has fit 0 for D03 = 1–3, and fit 1 for D08 = less than €50 and D09 = yes.

**Tie-break example:** `layered-monolith` scores 40 and `modular-monolith` scores 38. The difference is 2, which is 10 % of 40 or less. `layered-monolith` has complexity 1 and `modular-monolith` has 2, so `layered-monolith` wins.

## Complexity

Complexity of each architecture: 1 = very low, 2 = low, 3 = medium, 4 = high, 5 = very high.
The values are the same as the `complexity` field of each architecture card.

| Layer | Architecture | Complexity |
|---|---|---|
| deployment | `layered-monolith` | 1 |
| deployment | `modular-monolith` | 2 |
| deployment | `pipes-and-filters` | 2 |
| deployment | `serverless` | 3 |
| deployment | `microkernel` | 3 |
| deployment | `event-driven` | 4 |
| deployment | `microservices` | 5 |
| code | `layered` | 1 |
| code | `mvc-mvvm-family` | 1 |
| code | `vertical-slice` | 2 |
| code | `hexagonal` | 3 |
| code | `clean-onion` | 3 |
| code | `ddd` | 4 |
| code | `cqrs` | 4 |
| code | `event-sourcing` | 5 |
| frontend | `rendering-strategies` | 2 |
| frontend | `feature-sliced-design` | 2 |
| frontend | `state-management` | 2 |
| frontend | `bff` | 3 |
| frontend | `micro-frontends` | 5 |

## Stack choice

Choose the stack after the architecture. Apply the first rule that matches:

1. **Imposed stack.** If a constraint imposes a stack, use it. Label it `[IMPOSED]` in the report.
2. **Known stack (D04).** If the team knows a stack that covers the product type (D01), use it. Label it `[SUGGESTED]` and write in "Recommendation" that it was chosen because the team knows it.
   - If D04 lists several stacks, use the first one the user wrote.
   - For D01 = `web + API`, the stack is one frontend stack plus one backend stack, or one `fullstack` stack.
3. **No stack.** If D04 is `none` or empty, propose a stack that has a card. Label it `[SUGGESTED]` in the report. Write in "Recommendation" why it fits D01. Do not say the team knows it.
   - Choose only an `id` from `references/stacks/_INDEX.md`.
   - For D01 = `API`, propose one backend stack: `fastapi`, `django`, `nestjs` or `spring-boot`.
   - For D01 = `web`, propose one frontend or fullstack stack: `react`, `angular`, `nextjs` or `vue-nuxt`.
   - For D01 = `web + API`, propose one `fullstack` stack, or one frontend stack plus one backend stack.
   - When D03 = 1–3, propose one stack, not two: a `fullstack` card, or `django`.
   - Do not propose a stack named in a `forbidden-technology` constraint.
   - Example: D01 = web + API, D03 = 1–3, D04 = none. Propose `django` or `nextjs`. Reason: one framework covers the web UI and the API for 3 people.

Then check for conflicts:

- **Conflicts.** If the chosen stack clashes with a driver, keep the stack and explain the risk in "Risks and warnings". The person decides whether to change it.
  - Example: D10 = yes (real time) and a stack without real-time support.

If the chosen stack has no card, follow the special case "Stack without a card" of `SKILL.md`.

## Extra rules

Apply these after the score and the stack choice. They do not undo the hard filter or an imposed architecture (step 6).

**High-traffic API (code).** If D01 = API and D05 = more than 10,000, choose `vertical-slice` or `hexagonal` for the code layer. Do not choose `layered`. Prefer `vertical-slice` when D02 is low or medium. Prefer `hexagonal` when D02 is high.

**Real time.** If D10 = yes, recommend an event-driven path for live messages and presence: a message broker or a publish-subscribe system. Push those events to clients with WebSockets, or a library built on WebSockets. Write this in "Recommendation" even if the deployment winner is a monolith.

**Existing system.** If the user has a live system they want to modernize or evolve, recommend the strangler fig pattern by that name. New parts replace old ones one at a time while the current system keeps running. Do not recommend a full rewrite of that live system.
