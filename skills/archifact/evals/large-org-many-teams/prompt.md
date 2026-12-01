---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We are a logistics company with 40 developers in 8 teams, and we know Spring
Boot and React. We are building a platform for shipments, warehouses, billing
and tracking, with business rules that change each quarter. Tracking receives
more than 20,000 users at the same time, while billing has 50. The platform
connects to 6 external carriers, will store about 500 GB per year and must run
for more than 10 years. We have 18 months and a cloud budget of €5,000 per
month. What architecture do you recommend?
