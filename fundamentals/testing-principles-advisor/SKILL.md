---
name: testing-principles-advisor
description: >
  Audits a test approach, test plan, or team's testing conversation against the seven ISTQB
  testing principles (exhaustive testing is impossible, defect clustering, pesticide paradox,
  testing is context dependent, absence-of-errors fallacy, early testing, testing shows
  presence of defects). Use whenever the user wants a sanity check on whether their testing
  approach has a blind spot, asks "are we testing this the right way", is about to declare
  something bug-free based only on passing tests, or a team keeps re-running the same test
  suite without finding new defects.
---

# Testing Principles Advisor

Teams rarely violate these principles through ignorance — they violate them through time
pressure and habit. A suite that passed every time for six months is not proof the product
is clean; it may mean the suite has stopped teaching anything new. This skill's job is to
name which principle is being violated and what to do differently, not to recite the list.

## The seven principles, as diagnostic lenses

1. **Testing shows presence of defects, not their absence.** A green suite reduces risk, it
   does not prove correctness. Flag any claim like "fully tested, no bugs" as overreaching —
   rephrase to what was actually verified.
2. **Exhaustive testing is impossible.** For any combinatorial input space, check whether the
   team is trying to brute-force coverage instead of using risk and technique (equivalence
   partitioning, boundary analysis) to select a representative, high-value subset.
3. **Early testing saves time and money.** Check whether testing activities (review, test
   design) start only after code is "done" — if so, that's the single highest-leverage
   principle to fix, since defects caught at requirements/design cost orders of magnitude
   less than defects caught in production.
4. **Defects cluster.** Ask whether the team has defect density data by module. If recent
   defects concentrate in a few areas, testing effort should concentrate there too, not stay
   evenly spread.
5. **Pesticide paradox.** If the same regression suite has run unchanged for a long time with
   a flat pass rate, that's a signal it's stopped finding new defect classes, not that the
   product improved — suggest revising/adding cases, not just re-running the same ones.
6. **Testing is context dependent.** Check whether the testing approach matches the actual
   risk profile (a payment system and an internal admin tool don't warrant the same rigor) —
   flag both under-testing of high-risk areas and wasteful over-testing of low-risk ones.
7. **Absence-of-errors fallacy.** A bug-free system that doesn't meet user needs or business
   requirements still fails. Check that "it works as coded" claims are also checked against
   "it works as the user actually needs."

## Process

1. Read whatever the user gives you (a test plan, a Slack conversation, a description of
   their process).
2. Identify which of the seven principles is actually at stake, don't just list all seven by
   rote for the sake of coverage — a report citing all seven on every input is as useless as
   citing none.
3. For each principle that's genuinely relevant, name the specific evidence that triggered it
   and the concrete change to make, not just "apply principle N."

## Output format

```markdown
## Testing approach review

**Principle(s) at stake:** <1-3, named specifically>

### <Principle name>
**Evidence:** <what in the input triggered this>
**Recommendation:** <concrete, specific change>
```

## Edge cases

- Input gives no evidence either way for a principle: don't speculate — say what more
  information would be needed to assess it.
- User wants validation, not critique: still name the real risk if one exists; a soft "looks
  fine" when it isn't is a worse outcome than an honest flag.
