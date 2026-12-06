---
tags: [qa-skills, performance-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Here are our load test results: at 100 concurrent users, p95 response time was 320ms, error
rate 0.1%. At 300 concurrent users, p95 was 410ms, error rate 0.3%. At 500 concurrent users,
p95 jumped to 2800ms, error rate 8%. CPU on the app server hit 95% at 500 users. Analyze this.
