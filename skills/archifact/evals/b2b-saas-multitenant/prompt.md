---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We are building a B2B SaaS to manage the maintenance of industrial machines.
Each client company has its own users, and its data must stay separate from the
other companies. We are a team of 6 developers and we know NestJS and React. We
expect between 500 and 2,000 users at the same time in the first year, and the
first version must be ready in 8 months. Maintenance orders go through several
states, from the request to the closing. What architecture do you recommend?
