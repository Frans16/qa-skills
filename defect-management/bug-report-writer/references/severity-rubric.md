# Severity rubric

Use this as the default when the user/project has no severity rubric of their own. If a
project's bug tracker defines its own levels, use those instead and map accordingly.

## Critical
- Data loss or corruption
- Security vulnerability (auth bypass, data exposure, injection)
- Core flow completely blocked for all users (can't log in, can't check out, app crashes on
  launch) in production

## High
- Core flow blocked for a subset of users or in a specific (but common) condition
- Incorrect data shown that could cause a real-world wrong decision (wrong balance, wrong price)
- No workaround exists

## Medium
- Feature broken but a workaround exists
- Incorrect behavior in a non-core flow
- Affects a minority of users or an edge-case condition

## Low
- Cosmetic issue (visual glitch, typo, misalignment)
- Minor inconsistency with no functional impact

## Note on priority vs severity
Severity is about impact if the bug occurs; priority is about how soon it should be fixed,
and depends on factors severity doesn't capture (how close to release, how many users hit
it, business context). A Low-severity bug can still be High priority right before a demo.
Don't conflate the two fields if the tracker has both.
