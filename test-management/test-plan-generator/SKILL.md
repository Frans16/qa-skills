---
name: test-plan-generator
description: >
  Drafts a test plan — scope, strategy, risk areas, environments, entry/exit criteria, and
  schedule — from a feature spec, PRD, or sprint scope. Use whenever the user asks to "write a
  test plan", "draft a QA strategy", "define entry/exit criteria", needs to communicate test
  scope and risk to stakeholders before a release, or asks "what's our testing approach for
  this" for a feature, sprint, or release. Not for the test cases themselves (that's
  test-case-generator) — this is the plan that sits above them.
---

# Test Plan Generator

A test plan answers questions a test case table can't: how much time/people this needs, what
won't be tested and why, what risk that leaves, and what has to be true before testing starts
and before it's declared done. Write it for the audience that will act on it — a dev lead
deciding whether to cut scope, a PM deciding whether a release date is realistic — not as an
internal QA checklist.

## Inputs this skill expects

- The feature/release scope (a PRD, sprint board, or list of tickets)
- Timeline constraints, if any (a release date already set)
- Team size/composition for testing, if known
- Known risk areas the user already flagged (a fragile integration, a rushed feature)

If scope is a whole release with many features, ask whether the user wants one plan covering
all of it or one per feature — a single plan for ten unrelated features tends to be too vague
to act on.

## Process

1. Summarize scope: what's in, what's explicitly out (and why — "out" without a reason reads
   as an oversight, not a decision).
2. Derive risk areas from the scope itself: new integrations, changes to shared/critical
   code paths, areas with recent bugs, anything built under time pressure. Rank by
   likelihood × impact, not just impact alone.
3. Define the test strategy per risk level — not every feature needs the same rigor. A
   high-risk payment flow change warrants full regression + manual exploratory; a low-risk
   copy change warrants a smoke check.
4. Define entry criteria (what must be true before testing starts — e.g. build deployed to
   staging, no P0 bugs open) and exit criteria (what must be true to sign off — e.g. all
   High-priority cases pass, no open Critical/High bugs).
5. Call out dependencies and assumptions explicitly: environments needed, test data needed,
   access/credentials needed. These are the things that silently blow a schedule if missed.
6. If a timeline was given, map strategy to it realistically — flag if the given timeline
   doesn't fit the scope, rather than writing a plan that pretends it does.

## Output format

```markdown
# Test Plan: <feature/release name>

## Scope
**In scope:** ...
**Out of scope:** ... (with reason)

## Risk assessment
| Area | Risk | Reason |
|------|------|--------|
| ... | High/Med/Low | ... |

## Test strategy
<per risk area: what kind of testing, how much>

## Environments & test data
...

## Entry criteria
- [ ] ...

## Exit criteria
- [ ] ...

## Schedule
<only if timeline info was given>

## Risks & assumptions
...
```

## Edge cases

- No timeline given: produce the plan without a schedule section rather than inventing dates.
- Scope is a single small bugfix: a full test plan is overkill — say so, and offer a condensed
  version (risk note + exit criteria only) instead of forcing the full template.
