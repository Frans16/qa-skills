---
tags: [qa-skills, ai-based-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

We have a simple order state machine: Created -> Paid -> Shipped -> Delivered, with a
Cancelled state reachable from Created or Paid (but not from Shipped or Delivered). Generate
test cases from this model.
