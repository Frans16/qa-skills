---
tags: [qa-skills, performance-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's the performance test scenario for the flash-sale readiness check. Can you gate it
before we generate the k6 script?

## Performance test scenario: flash sale readiness

**Type:** Spike
**Target metrics:** p95 < 800ms, error rate < 1% at peak

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|
| GET /api/v1/products/:id | 60% | 0.5s |
| POST /api/v1/cart | 40% | 1s |

### Ramp profile
Ramp smoothly from 0 to 2000 concurrent users over 10 minutes, then hold at 2000 for 5
minutes before ramping back down.

### Pass/fail criteria
- p95 latency < 800ms during the peak hold
- error rate < 1% throughout the test

### Data/environment prerequisites
Production, measured traffic profile from last year's flash sale, warm cache.
