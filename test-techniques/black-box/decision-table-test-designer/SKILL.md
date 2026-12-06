---
name: decision-table-test-designer
description: >
  Applies the ISTQB decision table technique: builds a full combination table of conditions
  and their resulting actions, then derives one test case per distinct rule (collapsing
  don't-care combinations). Use whenever business logic depends on multiple independent
  conditions combining (e.g. discount rules, approval workflows, eligibility checks), the
  user asks for "decision table testing" or "combination testing for this logic", or a feature
  has several boolean/categorical inputs whose interaction determines the outcome.
---

# Decision Table Test Designer

Logic with several independent conditions is exactly where testers under-cover by instinct —
it's natural to test each condition in isolation and miss the combinations. A decision table
makes every combination explicit up front, so coverage gaps are visible before any test is
written, not discovered later when a specific combination breaks in production.

## Process

1. List every condition that independently affects the outcome (each a true/false or small
   enumerated set — if a condition has many values, consider equivalence partitioning it down
   to representative categories first).
2. Build the full combination table: 2^n rows for n boolean conditions. For non-boolean
   conditions, use their partitioned categories as the values.
3. For each combination, derive the expected action/outcome from the actual business rule —
   ask for the rule if it's not fully specified, rather than guessing at business logic.
4. Collapse combinations that are genuinely equivalent (the outcome doesn't depend on one of
   the conditions in that region of the table) — but state explicitly which combinations were
   collapsed and why, since an incorrect collapse silently drops real coverage.
5. One test case per surviving distinct rule (not one per original combination) — this is what
   makes decision tables efficient instead of combinatorially explosive.

## Output format

```markdown
## Decision table: <feature name>

| Rule | Condition A | Condition B | Condition C | → Action |
|------|--------------|--------------|--------------|-----------|
| 1 | True | True | — | Approved |
| 2 | True | False | True | Approved with review |
| 3 | True | False | False | Rejected |
| 4 | False | — | — | Rejected |

## Test cases derived
| ID | Rule | Preconditions | Expected result |
|----|------|----------------|-------------------|
| TC-1 | Rule 1 | A=true, B=true, C=any | Approved |
```

## Edge cases

- More than ~5 conditions, making the full table unwieldy: propose splitting into sub-tables
  by a dominant condition, or confirm with the user whether some conditions can be tested
  independently rather than combinatorially.
- Business rule for a combination is genuinely undefined (no stated expected action): flag it
  as a spec gap — a decision table that surfaces an undefined combination has already done
  useful work, don't paper over it with a guessed outcome.
