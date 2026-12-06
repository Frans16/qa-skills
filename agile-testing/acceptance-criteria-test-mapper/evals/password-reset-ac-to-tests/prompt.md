---
tags: [qa-skills, agile-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

User story: As a registered user, I want to reset my password via email so I can regain
access if I forget it.
AC1: Given a registered email, when I request a reset, then I receive a reset link valid for
30 minutes.
AC2: Given an expired reset link, when I click it, then I see an error and a way to request a
new link.
AC3: Given a reset link is already used once, when I click it again, then it is rejected.
Map these acceptance criteria to test cases.
