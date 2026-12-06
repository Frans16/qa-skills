---
name: test-progress-reporter
description: >
  Implements ISTQB test monitoring and control: turns raw test execution data (a test case
  table with pass/fail status, a bug tracker export, CI results) into a status report that
  states whether testing is on track against the plan, and recommends a concrete ship/no-ship
  verdict. Use whenever the user has in-progress or completed test results and needs a status
  update for stakeholders, asks "write a testing progress report" or "are we on track to ship",
  or needs a SIT/UAT-style summary from raw tracker data.
---

# Test Progress Reporter

The person reading this report usually isn't deciding whether one specific test case passed,
they're deciding whether to ship, extend the schedule, or pull in more help. Lead with that
decision, backed by the numbers, rather than burying the verdict under a wall of percentages.
This is the monitoring-and-control half of ISTQB's test process: comparing actual progress
against the plan and triggering a control action if there's a gap.

## Process

1. Recompute totals from the underlying data given, don't trust a stated pass rate at face
   value — a stale or miscounted summary is a common cause of a bad ship decision.
2. Compare actual progress against the plan if one exists (exit criteria, planned schedule) —
   monitoring without a baseline to compare against is just a status description, not control.
3. Lead with a verdict: on track / at risk / off track, plus ready-to-ship / ship-with-known-risk
   / not-ready if release timing is in scope — stated plainly with the one or two reasons that
   actually drive it.
4. Break down by module/risk area, not just one aggregate number — a 95% overall pass rate can
   hide one module sitting at 40%.
5. List open defects by severity with current status (blocking? workaround exists? already
   deferred with sign-off?) — a bare count doesn't tell the reader what the open bugs actually
   are.
6. Flag anything not yet tested or blocked (environment issues, out of scope, time-constrained
   skip) as explicitly as what was tested — an untested area is a risk in itself.
7. If this reveals testing is off track, state the control action implied (extend schedule,
   cut scope, add resources) rather than just reporting the gap and leaving the response to
   the reader.

## Output format

```markdown
# Test Progress: <scope>

**Status:** On track / At risk / Off track
**Verdict (if release-related):** Ready to ship / Ship with known risk / Not ready
**Reasoning:** <1-3 sentences, the actual drivers>

## Results overview
| Module | Total | Pass | Fail | Blocked | Pass rate |
|--------|-------|------|------|---------|-----------|

## Against the plan
<planned vs actual progress, if a plan/schedule exists>

## Open defects
| ID | Severity | Status | Blocking? |
|----|----------|--------|-------------|

## Not tested / out of scope
- ...

## Recommended action
<if off track or at risk: the specific control action>
```

## Edge cases

- No plan/baseline exists to compare against: report current state plainly and say explicitly
  that "on track" can't be assessed without one, rather than inventing an implicit baseline.
- Conflicting data sources (tracker says pass, bug tracker shows an open defect against the
  same case): surface the conflict, don't silently pick one source.
