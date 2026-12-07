---
tags: [qa-skills, performance-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here's the performance test requirement for the upcoming release. Can you normalize it before
we hand it to scenario design?

- Endpoint: `POST /api/v1/orders` (manual list — no OpenAPI spec available), requires a valid
  Bearer token (customer-scoped JWT).
- Business context: this is the order-submission endpoint for our checkout flow; it's the
  highest-traffic write path in the app.
- Traffic profile: **measured** from production analytics — 420 orders/minute sustained
  during the last two Friday evening peaks, captured via our APM dashboard.
- SLA target: p95 < 500ms, p99 < 900ms, error rate < 0.5%.
- Test objective: release readiness sign-off for the v2.14 checkout changes.
- Environment: staging, sized the same as production.
- Data/cache state: warm — staging was seeded from a production snapshot and cache is
  pre-warmed before the run.
- Known constraints: no rate limit or WAF throttling configured on this endpoint in staging.
- Duration/urgency: 30-minute sustained run, needs to complete by end of day Friday to make
  the release train.
