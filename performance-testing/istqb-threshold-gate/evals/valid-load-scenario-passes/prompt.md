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
**Target metrics:** p95 < 500ms, throughput 200 req/s, error rate < 0.1%

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|
| POST /api/v1/orders | 70% | 2s |
| GET /api/v1/cart | 30% | 1s |

### Ramp profile
Ramp to 200 users over 5 minutes, hold steady at 200 users for 30 minutes, ramp down over
5 minutes.

### Pass/fail criteria
- p95 latency < 500ms at 200 concurrent users
- error rate < 0.1%

### Data/environment prerequisites
Staging, production-sized, measured traffic profile from the last two Friday evening
peaks, warm cache seeded from a production snapshot.
