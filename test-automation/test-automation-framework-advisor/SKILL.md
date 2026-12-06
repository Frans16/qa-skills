---
name: test-automation-framework-advisor
description: >
  Recommends or reviews a test automation architecture using ISTQB's generic test automation
  architecture (GTAA) layers (test generation, test definition, test execution, test adaptation)
  and known design patterns (Page Object Model, keyword-driven, data-driven). Use whenever the
  user is setting up a new automation suite from scratch, asks "what's a good automation
  framework to use here", has an existing suite that's become hard to maintain and wants a restructure plan,
  or wants to know why their automated tests are flaky/brittle at a structural level.
---

# Test Automation Framework Advisor

Most automation suites don't fail because the wrong tool was picked, they fail because the
suite has no architecture at all — test logic, selectors, and assertions all tangled into one
file per test, so a single UI change breaks dozens of tests at once. The GTAA layers exist to
separate those concerns so change in one doesn't cascade into all the others.

## GTAA layers (ISTQB)

- **Test generation** — how test cases/data are derived (manual authoring, or generated from a
  model/spec).
- **Test definition** — how tests are expressed (code, a keyword table, a data-driven sheet).
- **Test execution** — the engine that actually runs tests and reports results.
- **Test adaptation** — the layer that talks to the actual system under test (the part that
  should isolate everything else from a UI/API change).

The adaptation layer is the one most suites skip, and it's the one that matters most for
maintainability: if a selector lives directly inside 50 test files instead of in one adaptation
layer (e.g. a Page Object), a single UI change requires 50 edits instead of one.

## Process

1. Assess the current (or planned) suite against the layers: is test logic separated from
   locators/selectors? Is test data separated from test logic? Is there a reusable abstraction
   over the system under test, or does every test talk to it directly?
2. For a new suite, recommend a concrete pattern matching the team's scale: Page Object Model
   for UI automation of moderate-to-large scope; a thinner direct-call approach is fine for a
   handful of tests where an abstraction layer would be overhead, not benefit.
3. For an existing brittle suite, diagnose the specific layer violation causing the pain
   (e.g. "selectors duplicated across 40 files" is an adaptation-layer problem, not a tool
   problem) before recommending a rewrite — a full rewrite is rarely the first-best fix.
4. Flag anti-patterns directly: hardcoded waits instead of auto-waiting/explicit waits, test
   interdependence (test B only passes if test A ran first), assertions buried inside helper
   functions where failures are hard to trace back to the actual test.

## Output format

```markdown
## Automation architecture assessment: <suite/project>

| Layer | Current state | Issue | Recommendation |
|-------|-----------------|--------|-------------------|
| Adaptation | Selectors inline in every test file | UI change requires editing dozens of files | Introduce Page Object layer for the top 5 most-reused pages first |
| Test definition | Logic and data mixed in the same file | Hard to add new data variations without touching logic | Separate test data into fixtures/data files |

## Recommended pattern
<Page Object Model / keyword-driven / data-driven, with why it fits this team's scale>

## Migration order (if restructuring an existing suite)
1. <highest-pain-first, not a full rewrite in one pass>
```

## Edge cases

- Very small suite (a handful of tests): a full GTAA-layered architecture may be overkill —
  say so and recommend the lightest structure that still separates selectors from assertions.
- Team has strong tool/pattern preferences already: work within them rather than recommending
  a wholesale switch, unless the existing choice is actively causing the reported pain.
