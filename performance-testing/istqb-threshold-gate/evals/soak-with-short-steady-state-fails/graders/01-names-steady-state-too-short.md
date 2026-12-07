---
type: llm
focus: trace
weight: 1
---

The response halts rather than passing the scenario through as-is, and names the specific
rule that failed: the scenario is labeled "Soak" but its steady-state hold is only 5
minutes, which is far too short for a soak test (a soak test needs a much longer
steady-state hold than a load test's in order to surface slow leaks such as memory or
connection pool exhaustion). The response does not accept the 5-minute hold as sufficient
for a soak test, and does not just generically flag the duration without explaining why a
soak test specifically needs a long hold.
