---
tags: [qa-skills, test-automation]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

Test case: TC-002 Wrong password shows inline error. Steps: 1. Go to /login 2. Enter valid
email, wrong password 3. Click submit. Expected: inline error shown, user stays on /login.
Our app uses data-testid attributes (email-input, password-input, login-submit,
login-error). Scaffold a Playwright test for this.
