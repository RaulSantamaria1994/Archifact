---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We have an 8-year-old PHP monolith for hotel bookings, with about 400,000 lines
of code and 5 % test coverage. The team of 12 developers wants to modernize it,
and 2 of them propose rewriting everything in Spring Boot. The system cannot
stop: it serves 3,000 users at the same time. We have 18 months for the
modernization. How should we evolve it?
