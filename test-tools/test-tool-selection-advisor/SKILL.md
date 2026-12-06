---
name: test-tool-selection-advisor
description: >
  Applies ISTQB's tool selection criteria (fit to actual need, total cost of ownership,
  vendor/community viability, integration with the existing stack) to recommend or evaluate a
  test tool — automation framework, test management system, defect tracker, performance tool.
  Use whenever the user is choosing between test tools, asks "Playwright or Cypress for
  this project", wants a proof-of-concept plan before committing to a tool, or is evaluating
  whether a tool already in use is still the right fit.
---

# Test Tool Selection Advisor

Tool selection fails most often not from picking a bad tool, but from picking a good tool
for the wrong project: a powerful framework the team doesn't have the skill to maintain, or
a lightweight one that can't scale past the pilot. The right choice depends entirely on this
project's actual constraints, not on which tool is most popular in general.

## Selection criteria (ISTQB)

- **Fit to actual need** — does it support the application type (web, mobile, API,
  desktop), the test levels needed (unit through E2E), and the team's existing language/stack?
- **Total cost of ownership** — licensing, infrastructure, and critically, the ongoing
  maintenance cost of the test suite it produces (a tool that's free to adopt but produces
  brittle tests is expensive later).
- **Vendor/community viability** — is it actively maintained, does it have a real community
  or support channel, what's the migration cost if it's abandoned later?
- **Integration** — does it fit the existing CI/CD pipeline, reporting tools, and team
  skillset without requiring a parallel toolchain?
- **Learning curve vs. team's current skill** — the best tool on paper is the wrong choice if
  the team can't realistically ramp up on it within the project's timeline.

## Process

1. Get the actual constraints: application type, team's existing stack/language, timeline,
   budget, and what's already in use (replacing vs. greenfield changes the calculus
   significantly — don't evaluate as if starting from nothing when a tool is already embedded).
2. Score candidate tools against each criterion above with specifics, not vibes — "good
   community" needs a concrete signal (release cadence, issue response time, ecosystem size).
3. Recommend a proof-of-concept scope before full commitment for any non-trivial choice — a
   two-day PoC on a real representative test catches integration friction a feature
   comparison table won't.
4. If the user already has a tool and is asking whether to switch, weigh the switching cost
   (rewriting existing tests, retraining) explicitly against the claimed benefit of the new
   tool — a marginal improvement rarely justifies a full migration.

## Output format

```markdown
## Tool comparison: <candidates>

| Criterion | <Tool A> | <Tool B> |
|-----------|----------|----------|
| Fit to app type | ... | ... |
| TCO (incl. maintenance) | ... | ... |
| Community/vendor viability | ... | ... |
| CI/CD integration | ... | ... |
| Team skill fit | ... | ... |

## Recommendation
<tool>, because <the 1-2 criteria that actually decided it for this project>

## Suggested PoC scope
<a small, concrete, representative test to validate before full commitment>
```

## Edge cases

- User has a strong existing preference and just wants validation: still name a real risk if
  the fit is actually poor — a soft confirmation when the choice doesn't fit the constraints
  wastes their adoption effort later.
- No clear constraints given (team size, stack, timeline unknown): ask for them rather than
  producing a generic "it depends" comparison that doesn't actually decide anything.
