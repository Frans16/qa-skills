---
tags: [qa-skills, test-automation]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Endpoint: POST /api/orders. Requires an 'items' array (required) and optional 'couponCode'.
Requires Bearer auth. Returns 201 with order object on success, 400 if items is empty, 401 if
no auth token. Generate API tests for this endpoint.
