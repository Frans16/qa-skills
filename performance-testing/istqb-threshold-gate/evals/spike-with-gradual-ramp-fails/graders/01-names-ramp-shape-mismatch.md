---
type: llm
focus: trace
weight: 1
---

The response halts rather than passing the scenario through as-is, and names the specific
rule that failed: the scenario is labeled "Spike" but its ramp profile is a smooth/gradual
10-minute ramp, which is the wrong workload shape for a spike test (a spike needs a sudden,
sharp jump in traffic, not a gradual ramp). The response does not accept the scenario as a
valid spike test, and does not just generically say something is "off" without naming the
ramp-shape mismatch specifically.
