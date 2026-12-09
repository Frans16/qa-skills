---
name: performance-test-scenario-generator
description: >
  Designs load, stress, soak, and spike test scenarios from non-functional requirements (target
  throughput, response time, concurrent users) or from production traffic patterns. Use
  whenever the user needs a performance test plan for a feature or release, asks "what should
  our performance test scenarios look like", has a latency/throughput NFR and needs test scenarios to
  validate it, or needs to know how to simulate realistic load for a given scale target.
---

# Performance Test Scenario Generator

A performance test is only as meaningful as how closely its load pattern matches reality.
A flat, unrealistic ramp to a round number of virtual users tells you little about actual
production risk; a scenario grounded in real traffic shape (peak hour distribution, request
mix, think time between actions) tells you whether the system holds up when it matters.

## Scenario types (and when each applies)

- **Load test** — expected normal-to-peak traffic, sustained. Validates the system meets its
  stated throughput/latency targets under realistic conditions.
- **Stress test** — pushed beyond expected peak until something breaks. Finds the actual
  breaking point and how the system fails (gracefully degrading vs. cascading failure).
- **Soak test** — sustained moderate load over a long duration. Finds slow leaks (memory,
  connection pool exhaustion) that short tests never surface.
- **Spike test** — a sudden, sharp increase in traffic (a flash sale, a viral post). Validates
  autoscaling/queueing behavior under abrupt load, not gradual ramp.

## Process

1. Get the target metrics (requests/sec, concurrent users, p95/p99 latency targets) from the
   NFR, or derive them from real production traffic data if available — a target invented
   without grounding in actual or projected usage tests the wrong number. Carry forward
   whether each traffic number is `measured` or `estimated` (e.g. from the requirement intake's
   tagged traffic profile) into the scenario's Traffic basis field below — never drop that
   tag, since it's what tells a reader how much to trust the scenario's realism.
2. Model a realistic request mix (which endpoints, in what proportion) and realistic think
   time between actions — a scenario hammering one endpoint at zero think time tests a
   pattern no real user produces.
3. Pick the scenario type(s) matching what's actually being validated: a release readiness
   check usually needs load + a stress test to find the ceiling; a suspected memory leak needs
   a soak test specifically.
4. Define pass/fail criteria up front, tied to the NFR (e.g. "p95 < 500ms at 200 concurrent
   users, error rate < 0.1%"), not just "see what happens" — a scenario with no stated
   threshold can't produce a pass/fail verdict.
5. Account for realistic data/cache state — a performance test against an empty, freshly
   seeded database will not reflect production, where tables are large and caches are warm.

## Output format

```markdown
## Performance test scenario: <scope>

**Type:** Load / Stress / Soak / Spike
**Target metrics:** p95 < 500ms, throughput 200 req/s, error rate < 0.1%
**Traffic basis:** measured / estimated — <source, e.g. "last 30 days production logs" or
"no real traffic data, estimated from expected launch-day usage">

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|

### Ramp profile
<e.g. ramp to 200 users over 5 minutes, hold for 30 minutes>

### Pass/fail criteria
- ...

### Data/environment prerequisites
<realistic data volume, warm cache state, isolated environment to avoid noisy-neighbor skew>
```

## Edge cases

- No real traffic data available to model request mix: use the documented expected usage
  pattern instead, and flag that the scenario's realism depends on that estimate being right.
- Target environment can't match production scale (smaller test environment): say so and
  propose scaling the target metrics proportionally, or flag that absolute pass/fail numbers
  won't be valid in a scaled-down environment.
