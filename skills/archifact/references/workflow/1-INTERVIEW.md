# Interview

Read this file in steps 1 and 2 of `SKILL.md`. It defines the data to collect and the profile to build.

## Contents
1. [Drivers](#drivers)
2. [Constraints](#constraints)
3. [Questions](#questions)
4. [Project profile](#project-profile)
5. [Example](#example)

## Drivers

A driver is a project characteristic that influences the decision. There are 14.
Write each value exactly as in the "Possible values" column: the decision matrix uses the same text.

| ID | Driver | Question | Possible values | Default | Critical |
|---|---|---|---|---|---|
| D01 | Product type | What are you going to build? | web, API, web + API, desktop | web + API | Yes |
| D02 | Domain complexity | How many business rules does it have? | low (mostly create, read, update and delete), medium (flows with states), high (many changing rules or several subdomains) | medium | Yes |
| D03 | Team size | How many people write code? | 1–3, 4–10, 11–30, more than 30 | 1–3 | Yes |
| D04 | Known stack | Which languages or frameworks does the team master? | free list | none | No |
| D05 | Scale | How many concurrent users do you expect in the first year? | fewer than 100, 100–10,000, more than 10,000 | fewer than 100 | Yes |
| D06 | Deadline | When do you need the first version? | less than 3 months, 3–12 months, more than 12 months | 3–12 months | Yes |
| D07 | Expected lifetime | How long will it be used? | less than 1 year, 1–5 years, more than 5 years | 1–5 years | No |
| D08 | Infrastructure budget | How much can you spend per month on servers? | less than €50, €50–500, more than €500 | less than €50 | No |
| D09 | Consistency | Is it a problem if a piece of data takes a few seconds to update? | yes (strong), no (eventual) | yes | No |
| D10 | Real time | Must changes be seen instantly, as in a chat? | yes, no | no | No |
| D11 | Offline | Must it work without an internet connection? | yes, no | no | No |
| D12 | Regulation | Are there legal or audit requirements? | none, audit, strict (finance, health) | none | No |
| D13 | Integrations | How many external systems does it connect to? | 0–2, 3–10, more than 10 | 0–2 | No |
| D14 | Data volume | How much data will you store in the first year? | less than 10 GB, 10 GB–1 TB, more than 1 TB | less than 10 GB | No |

- A **critical** driver changes the architecture the most.
- **D04 is not scored.** It only decides the stack, in step 3 (`2-DECISION.md`, section "Stack choice").

## Constraints

A constraint is something the user imposes. Always respect it (principle I).

| Type | Meaning | Example |
|---|---|---|
| `imposed-technology` | A technology that must be used | "We must use Angular" |
| `forbidden-technology` | A technology that must not be used | "No Java" |
| `imposed-architecture` | An architecture that must be used | "I want microservices" |
| `provider` | A cloud or hosting provider that must be used | "Only Azure" |
| `max-budget` | A spending limit | "At most €20 per month" |

A known stack (D04) is a preference, not a constraint. A stack is a constraint only when the user says it is mandatory.

## Questions

A **round** is one message that asks questions and then waits for the user's answers.
Fill every driver you can from the description before you ask.

### Missing values

| Situation | Action |
|---|---|
| The description gives a value | Use it. Origin: `user`. |
| The user says they do not know | Use the default of that driver. Origin: `assumed`. Do not ask it again. |
| The user has no deadline or no estimate | Use the default. Origin: `assumed`. Do not ask. |
| A non-critical driver has no value | Use the default. Origin: `assumed`. Do not ask. |
| A critical driver has no value | Ask. Do not write the report in that message. |

Critical drivers: D01, D02, D03, D05 and D06.

**Example.** The user says "I do not have a deadline for the first version."
This is unknown. It is not D06 = more than 12 months.
Use D06 = 3–12 months. Origin: `assumed`. List it in "Assumptions".

If 0 critical drivers are missing, skip questions and build the profile.

### Rounds (FR-003)

1. Ask only missing critical drivers.
2. Use the text in the "Question" column of the driver table.
3. Ask at most 5 questions per round.
4. Stop after the questions. Wait for the answer. Do not write the report.
5. Run at most 2 rounds.

**Example (round 1).** Description: "I want to build an app."
Missing critical drivers: D01, D02, D03, D05 and D06.
Ask those 5 questions. Do not write the report.

### Defaults after 2 rounds (FR-004)

After 2 rounds, use the default of each driver that has no value yet.
Set origin to `assumed`.
List every `assumed` value in the "Assumptions" section of the report.

**Example.** The user says they do not know the number of users or the deadline.
Use D05 = fewer than 100 and D06 = 3–12 months.
List both in "Assumptions". Do not ask those 2 drivers.

## Project profile

Build the profile with this template. It is the input of step 3.

**Drivers**

| ID | Value | Origin |
|---|---|---|
| D01 | `<value>` | `user` or `assumed` |
| … | … | … |
| D14 | `<value>` | `user` or `assumed` |

- `user`: the value comes from what the user wrote or answered.
- `assumed`: the user did not give it and the value is the default of the driver table.

**Priorities:** the ids of the drivers that the user marks as most important, or "None".

**Constraints:** one line per constraint, as `<type>: <value>`, or "None".

**Stack:** the stack the user named (imposed or known), or "None".

## Example

**Description from the user**

> We are 4 developers and we want a booking app for a chain of 3 gyms. Members book classes on the web and the staff manages the timetable. We know Vue and NestJS. Around 300 members may use it at the same time at peak hours. We need a first version in 4 months. Payments go through Stripe.

**Resulting profile**

| ID | Value | Origin |
|---|---|---|
| D01 | web + API | `user` |
| D02 | medium (flows with states) | `user` |
| D03 | 4–10 | `user` |
| D04 | Vue, NestJS | `user` |
| D05 | 100–10,000 | `user` |
| D06 | 3–12 months | `user` |
| D07 | 1–5 years | `assumed` |
| D08 | less than €50 | `assumed` |
| D09 | yes (strong) | `assumed` |
| D10 | no | `assumed` |
| D11 | no | `assumed` |
| D12 | none | `assumed` |
| D13 | 0–2 | `user` |
| D14 | less than 10 GB | `assumed` |

**Priorities:** None.

**Constraints:** None. Vue and NestJS are known stacks (D04), not imposed ones.

**Stack:** Vue and NestJS (known).

**Why each `user` value:**
- D02 is medium because a booking moves through states (booked, cancelled, attended).
- D05 is 100–10,000 because the user expects 300 concurrent members.
- D06 is 3–12 months because the first version is due in 4 months.
- D13 is 0–2 because Stripe is the only external system.
