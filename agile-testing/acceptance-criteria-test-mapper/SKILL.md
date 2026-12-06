---
name: acceptance-criteria-test-mapper
description: >
  Maps Given/When/Then (Gherkin) or plain-language acceptance criteria to concrete test cases,
  and flags acceptance criteria with no corresponding test and tests with no traceable
  criterion. Use whenever the user has a user story with acceptance criteria and wants test
  coverage traced to it, asks "are all the ACs covered by a test yet", works in BDD/Gherkin and
  wants scenarios reviewed for completeness, or needs to verify a story meets its definition
  of done from a testing standpoint.
---

# Acceptance Criteria Test Mapper

In agile delivery, acceptance criteria are often the only formal test basis a story gets, so a
gap between AC and test coverage is a gap in what's actually verified before calling a story
done. This skill's core output is the traceability itself — which criterion maps to which
test, and which don't map to anything in either direction — not a rewrite of the AC.

## Process

1. Parse each acceptance criterion into a distinct testable condition. Given/When/Then
   scenarios usually map one-to-one already; plain-language AC often bundles multiple
   conditions into one bullet and needs splitting first.
2. For each condition, confirm at least one test case exists that would actually fail if that
   condition were violated — a test that merely mentions the same feature area doesn't count
   as coverage of a specific criterion.
3. Flag criteria with no mapped test (a coverage gap) and tests with no traceable criterion
   (either a criterion was missed in the story, or the test is testing something out of the
   story's actual scope — both worth surfacing, for different reasons).
4. For BDD scenarios specifically, check scenario quality: each scenario should test one
   behavior (a Then clause with multiple unrelated assertions is a sign of an overloaded
   scenario that should split), and Given/When/Then should describe behavior, not
   implementation detail (avoid steps that only make sense by reading the underlying code).

## Output format

```markdown
## Traceability: <story/feature>

| Acceptance criterion | Mapped test(s) | Status |
|------------------------|-------------------|--------|
| User sees error on invalid email | TC-003 | Covered |
| Order total recalculates after discount applied | — | Gap |

## Tests with no traceable criterion
| Test | Likely reason |
|------|------------------|
| TC-011 | Tests a related but out-of-scope edge case — confirm if it belongs in this story |

## Scenario quality notes (if Gherkin)
- Scenario "<name>" bundles 3 unrelated Then assertions — consider splitting
```

## Edge cases

- Acceptance criteria are vague enough that they can't be mapped to a specific test
  ("works correctly"): flag this as an AC quality issue to raise with the story's author,
  rather than inventing a specific interpretation to force a mapping.
- Story has many small criteria with one combined test covering several at once: that's fine
  if the test would genuinely fail for a violation of any of them — confirm that's actually
  true rather than assuming from the test's name.
