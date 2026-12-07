---
tags: [qa-skills, performance-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's the performance test scenario for the checkout release. Can you gate it before we
generate the k6 script?

## Performance test scenario: checkout release readiness

**Type:** Load
**Target metrics:** throughput 200 req/s at 200 concurrent users

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|
| POST /api/v1/orders | 70% | 2s |
| GET /api/v1/cart | 30% | 1s |

### Ramp profile
Ramp to 200 users over 5 minutes, hold for 30 minutes, ramp down over 5 minutes.

### Pass/fail criteria
We'll run it and see how the results look, then decide if it's acceptable.

### Data/environment prerequisites
Staging, production-sized, measured traffic profile, warm cache seeded from a production
snapshot.
