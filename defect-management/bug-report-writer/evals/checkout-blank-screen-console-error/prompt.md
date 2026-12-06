---
tags: [qa-skills, defect-management]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's what happened: I was on the checkout page, clicked submit with a valid card, and got
a blank white screen. Console showed: "TypeError: Cannot read properties of undefined
(reading 'total') at OrderSummary.jsx:42". This was on Chrome, staging environment, build
v2.4.1. Write a bug report from this.
