---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We are building a public weather data API with FastAPI. It has no web interface:
clients call 40 endpoints that read forecasts and history. We expect more than
15,000 clients at the same time at peak hours. We are 5 developers, the business
rules are simple, and we have 4 months for the first version. What architecture
do you recommend?
