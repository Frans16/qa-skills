---
name: sprint-test-planner
description: >
  Plans testing activity within a single sprint — mapping stories to testing tasks, flagging
  stories at risk of missing their definition of done, and balancing testing load across the
  sprint instead of back-loading it at the end. Use whenever the user is sprint planning and
  wants to factor in testing effort, asks "what's the testing plan for this sprint", notices testing
  always gets crunched at the end of the sprint, or wants to check whether sprint scope is
  realistic given testing capacity.
---

# Sprint Test Planner

The most common agile testing failure mode is testing happening entirely in the last two days
of the sprint, because stories finish development late and testing was treated as a phase
after coding rather than an activity running alongside it throughout. This skill's job is to
plan testing as parallel work tied to each story's own readiness, not as one block at the end.

## Process

1. For each story in the sprint, identify what testing it actually needs given its risk and
   complexity (pair with `risk-based-test-strategist` if a fuller risk breakdown is useful) —
   not every story needs the same depth.
2. Identify dependencies between stories that affect test sequencing (story B's tests can't
   start until story A is merged because B builds on A's feature) — these create the real
   schedule risk, not just raw story count.
3. Distribute testing effort across the sprint timeline, tied to when each story is expected
   to be dev-complete, rather than planning all testing for the sprint's last days regardless
   of when stories actually land.
4. Flag stories at risk of missing a proper test pass: large or high-risk stories with little
   buffer between their expected dev-complete date and the sprint end, or testing-dependent on
   another team/environment not yet confirmed ready.
5. State the definition of done's testing bar explicitly per story (not just "tested") — what
   specifically needs to pass for this story to count as done.

## Output format

```markdown
## Sprint test plan: <sprint name/number>

| Story | Risk | Testing needed | Expected dev-complete | Test window | At risk? |
|-------|------|-------------------|---------------------------|----------------|------------|
| Checkout discount logic | High | Decision table + E2E regression | Day 3 | Day 3-5 | No |
| Admin label rename | Low | Smoke only | Day 6 | Day 6 | Yes — only 1 day of buffer |

## Capacity check
<testing effort needed vs. available tester-days this sprint, and the gap if any>

## Recommended action if overcommitted
<cut scope / extend sprint / reduce rigor on low-risk stories — named specifically>
```

## Edge cases

- Story scope changes mid-sprint: flag that the test plan needs revisiting rather than letting
  it silently go stale against the original scope.
- No testing capacity data given (how many tester-days available): ask for it rather than
  assuming unlimited capacity — a plan with no capacity check can't actually say whether the
  sprint is over-committed.
