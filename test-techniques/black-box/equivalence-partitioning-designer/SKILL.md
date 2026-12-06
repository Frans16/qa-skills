---
name: equivalence-partitioning-designer
description: >
  Applies the ISTQB equivalence partitioning technique: splits an input's value space into
  partitions the system should treat identically, then picks one representative test per
  partition (valid and invalid). Use whenever the user has an input field, parameter, or data
  range to test and wants efficient coverage without testing every possible value, asks
  "partition testing for this field", or wants test cases for a form/API parameter without
  brute-forcing every value.
---

# Equivalence Partitioning Designer

Testing every possible input value is both impossible and pointless, because the system
almost always treats whole ranges of input the same way internally. Equivalence partitioning
finds those ranges (partitions) so one test per partition gives the same confidence as testing
every value in it, at a fraction of the cost.

## Process

1. For the given input, identify every partition the system is likely to treat distinctly:
   - Valid partitions (the input is accepted, following the documented rule)
   - Invalid partitions — each distinct *reason* for rejection is its own partition (empty,
     too long, wrong type, wrong format are different partitions, not one "invalid" bucket)
2. For enumerated/categorical inputs (a role, a status), each distinct category is its own
   partition.
3. Pick one representative value per partition — a value firmly inside it, not at its edge
   (edges belong to boundary value analysis, a separate technique — pair this skill with
   boundary-value-analysis-designer when both are warranted).
4. State the partitioning logic explicitly in the output, not just the final test values — the
   reasoning is what lets someone else verify the partitions are actually distinct.

## Output format

```markdown
## Equivalence partitions: <input name>

| Partition | Type | Representative value | Expected result |
|-----------|------|------------------------|-------------------|
| Valid: standard email | Valid | user@example.com | Accepted |
| Invalid: missing @ | Invalid | userexample.com | Rejected — format error |
| Invalid: empty | Invalid | (empty string) | Rejected — required error |
```

## Edge cases

- Input has dependencies on other fields (valid partition for field A depends on field B's
  value): note the dependency and partition the combination, don't partition each field in
  isolation if that misses the real behavior.
- Partition boundaries are themselves ambiguous or undocumented (e.g. "reasonable length" with
  no stated max): flag it as a spec gap rather than guessing a number.
