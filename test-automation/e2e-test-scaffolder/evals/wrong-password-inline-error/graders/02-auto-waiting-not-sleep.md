---
type: llm
focus: trace
weight: 1
---

The test uses an auto-waiting Playwright assertion (e.g. expect(locator).toBeVisible())
rather than a manual sleep/waitForTimeout to wait for the error to appear.
