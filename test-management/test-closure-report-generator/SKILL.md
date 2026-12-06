---
name: test-closure-report-generator
description: >
  Implements the ISTQB test completion (closure) activity: produces a test closure report
  documenting what was tested, what exit criteria were met or waived, outstanding defects
  carried forward, and lessons learned. Use whenever testing for a release/feature/project is
  wrapping up and needs formal closure, the user asks for a "test summary report" or "lessons
  learned from this round of testing", or a project is ending and test artifacts need archiving with a
  clear handover.
---

# Test Closure Report Generator

Test closure is the activity teams skip most often, because by the time testing wraps up
there's already pressure to move to the next thing. Skipping it has a real cost: open defects
with no clear owner, test assets nobody can find for the next release, and the same process
mistakes repeating because nobody wrote down what slowed this round down.

## Process

1. Confirm all planned test activities actually concluded (or state which didn't and why) —
   closure means deciding and documenting, not necessarily that everything finished as planned.
2. State exit criteria status explicitly: met, not met (with justification for proceeding
   anyway if that's the decision), or waived by whom.
3. List defects carried forward with current status and an owner — an open defect with no
   named owner at closure is how defects get silently dropped.
4. Capture lessons learned as specific, actionable items (what process step caused delay or
   missed a defect class), not generic retrospective platitudes — "communication could be
   better" helps nobody; "environment provisioning took 2 days longer than planned because
   staging access wasn't requested until test execution started" is actionable.
5. Note where test artifacts (test cases, scripts, data, reports) are stored for handover,
   since the point of closure is that someone else can pick this up later without re-deriving
   context.

## Output format

```markdown
# Test Closure Report: <scope>

## Summary
<what was tested, over what period, by whom>

## Exit criteria status
| Criterion | Status | Notes |
|-----------|--------|--------|
| All High-priority cases pass | Met | |
| Zero open Critical defects | Waived | 1 Critical deferred to hotfix, sign-off: <name> |

## Defects carried forward
| ID | Severity | Status | Owner |
|----|----------|--------|--------|

## Lessons learned
| Observation | Impact | Recommendation for next time |
|--------------|--------|----------------------------------|

## Artifact location
<where test cases, scripts, data, and reports are stored>
```

## Edge cases

- Testing is closing early/incomplete due to a forced deadline: say so plainly in the summary
  and in the exit criteria section rather than writing the report as if closure were planned
  and complete.
- No lessons-learned input was gathered from the team: don't fabricate generic ones — note
  that this section needs a retro conversation before it can be filled in meaningfully.
