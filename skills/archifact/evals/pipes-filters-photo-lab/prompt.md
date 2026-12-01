---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We are 4 developers building an app for a print shop. Customers upload photos.
Each photo must be resized, then watermarked, then queued for print, in that
order. We process about 20 GB of photos per week. Launch in 5 months. What
architecture do you recommend?
