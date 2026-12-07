---
tags: [qa-skills, performance-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's the performance test scenario meant to catch a suspected memory leak. Can you gate
it before we generate the k6 script?

## Performance test scenario: suspected memory leak in session service

**Type:** Soak
**Target metrics:** p95 < 400ms, error rate < 0.1%, stable memory usage throughout

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|
| GET /api/v1/session | 80% | 3s |
| POST /api/v1/session/refresh | 20% | 5s |

### Ramp profile
Ramp to 150 users over 2 minutes, hold steady at 150 users for 5 minutes, ramp down over
2 minutes.

### Pass/fail criteria
- p95 latency < 400ms throughout
- error rate < 0.1%
- memory usage does not trend upward over the hold period

### Data/environment prerequisites
Staging, production-sized, estimated moderate traffic profile, warm cache.
