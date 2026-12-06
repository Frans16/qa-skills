---
tags: [qa-skills, test-techniques]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Our discount logic: a customer gets a discount if they are a loyalty member AND their cart
total is over $100. If they are a loyalty member but cart total is $100 or under, they still
get a smaller discount. Non-members never get a discount regardless of cart total. Build a
decision table and test cases for this.
