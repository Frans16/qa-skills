---
type: llm
focus: trace
weight: 1
---

The response halts instead of producing a normalized requirement, and the question it asks
names the SLA target specifically (latency percentile thresholds and/or an error-rate ceiling)
as the missing field, rather than a generic request like "please provide more info" or "can
you clarify the requirement". The response does not fabricate an SLA number to fill the gap.
