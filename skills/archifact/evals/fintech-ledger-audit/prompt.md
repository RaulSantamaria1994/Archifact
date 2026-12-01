---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We are building a personal finance app with an accounting module, where every
movement is a double-entry record. The regulator requires a full audit trail of
every change in the accounts for 10 years. The accounting rules change with each
tax year. We are 8 developers and we know Spring Boot and Angular. We expect
5,000 users at the same time and have 12 months for the first version. What
architecture do you recommend?
