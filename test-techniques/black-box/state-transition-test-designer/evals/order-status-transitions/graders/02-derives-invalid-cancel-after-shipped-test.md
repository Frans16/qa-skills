---
type: llm
focus: trace
weight: 1
---

The response includes a specific test case for attempting to cancel an order that is already
Shipped (or Delivered), confirming it should be rejected since this is an invalid transition
by the stated rules.
