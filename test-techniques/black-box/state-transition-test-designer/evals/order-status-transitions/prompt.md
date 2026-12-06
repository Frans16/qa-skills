---
tags: [qa-skills, test-techniques]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

An order has these states: Draft, Placed, Shipped, Delivered, Canceled. Valid transitions:
Draft->Placed (checkout), Placed->Shipped (warehouse ships it), Shipped->Delivered (carrier
confirms), Placed->Canceled (customer cancels before shipping). Once Shipped, an order cannot
be canceled. Give me a state transition test design for this.
