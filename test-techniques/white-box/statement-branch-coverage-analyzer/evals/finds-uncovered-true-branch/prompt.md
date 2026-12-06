---
tags: [qa-skills, test-techniques]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's the function and a coverage report:

```js
function calculateShipping(order) {
  if (order.weight > 50) {
    return order.weight * 2.5;
  } else {
    return order.weight * 1.5;
  }
}
```

Coverage report: the `else` branch (weight <= 50) is covered by existing tests, but the `if`
branch (weight > 50) has never been exercised. What test do I need to add?
