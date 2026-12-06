---
name: e2e-test-scaffolder
description: >
  Scaffolds end-to-end test specs (Playwright by default; adapts to Cypress or WebdriverIO
  if the project already uses one) from a written test case or user flow description. Use
  whenever the user wants to turn a manual test case into automated E2E code, says "scaffold
  a Playwright test for this", "automate this test case", "convert this scenario to
  Cypress", or has a test case table and wants it turned into runnable specs. Not for API-only
  tests (api-test-generator) or for writing the test cases themselves (test-case-generator).
---

# E2E Test Scaffolder

The gap between "we wrote the test case" and "we have automated coverage" is usually just
that nobody translated it into code yet. This skill does that translation — but a scaffolded
test is only as good as its selectors and assertions, so prioritize correctness over speed:
a flaky or over-broad generated test is worse than no test, because it trains the team to
ignore CI failures.

## Inputs this skill expects

- The test case or flow to automate (steps + expected result).
- The app's existing test setup, if any — check the repo for an existing `playwright.config`,
  `cypress.config`, or similar before assuming a framework or convention.
- How the app exposes stable selectors: `data-testid` attributes, ARIA roles, or neither (if
  neither, flag this as a blocker — brittle selectors based on CSS classes or text content
  that's likely to change are a known source of flaky E2E suites).

## Process

1. Check the repo for an existing E2E framework and config before scaffolding a new one —
   introducing a second framework alongside an existing one creates maintenance debt the user
   didn't ask for.
2. Map each test case step to a concrete action (`page.click`, `page.fill`, navigation) using
   the most stable selector available, in this preference order: `data-testid` > ARIA
   role/label > visible text > CSS selector (last resort — flag it as fragile if used).
3. Map the expected result to an explicit assertion, not just "no error thrown" — assert the
   actual visible state (text present, element visible, URL changed, API response received).
4. Use the framework's built-in auto-waiting (Playwright's `expect(...).toBeVisible()`,
   not manual `sleep`/`waitForTimeout`) — hardcoded waits are the single most common cause of
   flaky generated E2E tests.
5. Isolate test data: each test should set up and tear down its own state, not depend on
   execution order or leftover data from a previous run.
6. Name the generated test file and describe blocks to match the test case's module/scenario
   naming, so a failing CI run maps back to a human-readable test case.

## Output format

Generate an actual runnable spec file, e.g. for Playwright:

```ts
import { test, expect } from '@playwright/test';

test.describe('Login', () => {
  test('TC-002: wrong password shows inline error', async ({ page }) => {
    await page.goto('/login');
    await page.getByTestId('email-input').fill('user@example.com');
    await page.getByTestId('password-input').fill('wrong-password');
    await page.getByTestId('login-submit').click();
    await expect(page.getByTestId('login-error')).toBeVisible();
    await expect(page).toHaveURL('/login');
  });
});
```

## Edge cases

- No stable selectors exist in the app at all: say so explicitly and offer the least-fragile
  option available (ARIA role/label over raw CSS/text) rather than silently generating a
  brittle test and letting the user discover that in the next flaky CI run.
- Test case depends on external state (a third-party payment sandbox, an email inbox):
  flag what needs mocking/stubbing rather than generating a test that calls the real service.
