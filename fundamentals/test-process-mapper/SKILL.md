---
name: test-process-mapper
description: >
  Maps a team's existing workflow onto the ISTQB fundamental test process (test planning,
  monitoring and control, test analysis, test design, test implementation, test execution,
  test completion) and reports which activities are missing, merged, or out of order. Use
  whenever the user wants to assess test process maturity, asks "what's missing from how we
  test", is setting up a QA process for a new team, or wants to know which ISTQB test process
  activity a given task (writing a test plan, triaging bugs, deriving test conditions) belongs to.
---

# Test Process Mapper

Most teams do most of these activities already, just without naming them, which makes gaps
invisible. A team that writes test cases straight from a ticket, with no separate test
condition/test analysis step, will systematically under-cover edge cases — not because
anyone decided to skip it, but because the activity was never named as its own step, so there
was nothing to check it got done.

## The seven activities (ISTQB fundamental test process)

1. **Test planning** — define objectives, approach, scope, resources, schedule.
2. **Test monitoring and control** — compare actual progress against the plan, adjust.
3. **Test analysis** — derive test conditions from the test basis (what to test).
4. **Test design** — turn conditions into concrete test cases and data (how to test it).
5. **Test implementation** — organize cases into a runnable suite/procedure, prepare
   environment and data.
6. **Test execution** — run the tests, log actual vs expected results.
7. **Test completion** — close out (archive artifacts, report lessons learned, hand over
   open defects).

Note activities 3 and 4 (analysis and design) are frequently collapsed into one "write test
cases" step. That's fine for small scope, but at larger scope separating them is what makes
test condition coverage checkable before time is sunk into writing detailed cases for the
wrong things.

## Process

1. Get a description of the team's actual workflow (a process doc, or just "here's what we do").
2. Map each described activity onto one of the seven, and flag:
   - Activities done but unnamed (fine, just note the mapping)
   - Activities skipped entirely (the actual gap worth raising)
   - Activities done out of order in a way that causes rework (e.g. test design starting
     before requirements are stable enough to analyze)
3. For each real gap, state the concrete risk of leaving it unaddressed, not just "ISTQB says
   you should have this" — a process checklist with no stated consequence gets ignored.

## Output format

```markdown
## Test process map

| ISTQB activity | Present in current process? | Notes |
|---|---|---|
| Test planning | Yes/No/Partial | ... |
| Monitoring & control | ... | ... |
| Test analysis | ... | ... |
| Test design | ... | ... |
| Test implementation | ... | ... |
| Test execution | ... | ... |
| Test completion | ... | ... |

## Gaps worth addressing
1. <gap> — risk if left unaddressed: <concrete consequence>
```

## Edge cases

- Very small team/project where a lightweight process is appropriate: don't recommend full
  ceremony for all seven activities — note which can reasonably stay informal given the scale,
  and only flag gaps that carry real risk at that scale.
