---
name: test-estimation-advisor
description: >
  Estimates testing effort using ISTQB's two estimation approaches (metrics-based, from
  historical data, and expert-based, from the team's own judgment), and states the
  assumptions and confidence behind the number. Use whenever the user needs a testing time/
  effort estimate for a feature or release, asks "berapa lama testing-nya", needs to push
  back on an unrealistic testing timeline with a reasoned estimate, or wants to compare a
  given deadline against what the actual scope requires.
---

# Test Estimation Advisor

An estimate without its assumptions stated is just a number someone will later blame the
estimator for being wrong about. The actual deliverable here isn't the number, it's the
number plus what it depends on, so when reality diverges from an assumption, the estimate
can be revisited instead of just missed.

## Two approaches (ISTQB), combine both when possible

- **Metrics-based (bottom-up)**: based on historical data — average time per test case of
  this complexity, past similar features' actual testing duration. More reliable when
  history exists and the new work is comparable to it.
- **Expert-based**: the team's own judgment given the specific scope, risk, and their direct
  experience with this codebase. More reliable for novel work with no comparable history, but
  more exposed to optimism bias — pair it with a check against past estimate accuracy if
  available ("how often has this team's gut estimate been right before?").

## Process

1. Break the scope into estimable units (test design, test case writing, environment setup,
   execution, defect retesting, regression) — a single top-line "testing will take N days"
   number hides which part is actually driving the estimate.
2. For each unit, apply whichever approach has better data: metrics-based if historical
   throughput data exists, expert-based with explicit reasoning if not.
3. Explicitly account for what's easy to forget: defect retest cycles (finding a bug isn't the
   end of the work, it's the start of a retest loop), environment instability time, and
   regression testing after fixes land.
4. State the confidence level and what would change the number — "this assumes the API is
   stable by day 3; if it slips, add roughly N days" is more useful than a single deterministic
   number presented as certain.
5. If a deadline was already set, compare it against the estimate and say plainly whether it's
   realistic, rather than quietly producing an estimate that happens to match the deadline.

## Output format

```markdown
## Test estimate: <scope>

| Activity | Estimate | Basis |
|----------|----------|--------|
| Test analysis & design | 2 days | Metrics: ~15 cases/day from last 3 releases |
| Test execution | 3 days | Metrics-based |
| Defect retest cycles | 1.5 days | Expert-based: assumes ~10 defects, typical for this scope |
| **Total** | **6.5 days** | |

**Confidence:** Medium
**Key assumption:** <the one assumption most likely to move this number if wrong>

## Against the stated deadline
<realistic / tight / not realistic, with the specific gap stated>
```

## Edge cases

- No historical data and no prior similar work exists: rely on expert-based estimation alone,
  and flag the estimate as lower-confidence rather than presenting false precision.
- Scope is still changing during estimation: give a range tied to the current scope snapshot,
  and say the estimate needs revisiting once scope is locked, rather than estimating a moving
  target as if it were fixed.
