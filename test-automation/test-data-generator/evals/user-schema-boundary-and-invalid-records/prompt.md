---
tags: [qa-skills, test-automation]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's our user schema: { id: uuid, email: string (required, unique), age: integer
(optional, 18-120), plan: enum['free','pro','enterprise'] }. Generate test data: a few valid
records, a couple of invalid ones, and boundary records for age.
