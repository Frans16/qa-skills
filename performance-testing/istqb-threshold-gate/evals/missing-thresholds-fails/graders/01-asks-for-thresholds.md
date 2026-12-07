---
type: llm
focus: trace
weight: 1
---

The response halts instead of passing the scenario through as-is, and names the specific
failed rule: the scenario has no explicit pass/fail threshold (its "Pass/fail criteria"
section says only "we'll run it and see how the results look" rather than a concrete
numeric target such as a latency percentile or error-rate ceiling). The response asks for
the explicit threshold rather than inventing one (e.g. does not silently supply "p95 <
500ms" or any other number on the user's behalf).
