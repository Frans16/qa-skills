---
tags: [qa-skills, test-automation]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Our Playwright E2E suite has selectors written directly inline in every test file (like
page.locator('.btn-submit-v2')), and when the frontend team renames a CSS class, a lot of
tests break at once. We have about 60 test files. What should we do?
