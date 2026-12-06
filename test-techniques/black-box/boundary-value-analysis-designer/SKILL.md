---
name: boundary-value-analysis-designer
description: >
  Applies the ISTQB boundary value analysis technique: derives test cases at and immediately
  around the edges of valid/invalid partitions, where off-by-one defects actually live. Use
  whenever the user has a numeric range, length limit, date range, or any bounded input and
  wants edge-case test values, asks "boundary testing for this field", or already has
  equivalence partitions and wants the boundary values for each.
---

# Boundary Value Analysis Designer

Defects cluster at boundaries far more than in the middle of a valid range — off-by-one
errors in a comparison operator (`<` vs `<=`) only show up exactly at the edge. A single
mid-range representative value, the kind equivalence partitioning picks, will not catch that
class of bug. This technique exists specifically to catch it.

## Process

1. For each bounded partition, identify the exact boundary values: the minimum, the value just
   below the minimum, the maximum, and the value just above the maximum (3-value or 2-value
   analysis — use 3-value, testing min, min-1, min+1 around each edge, unless the user
   specifically wants the lighter 2-value variant for speed).
2. For a range with both a lower and upper bound, generate boundaries for both ends — don't
   stop at just the maximum, the minimum edge is just as prone to off-by-one errors.
3. For derived/implicit boundaries (e.g. pagination page size, a date range calculated from
   "last 30 days"), compute the actual boundary values rather than leaving them abstract —
   "30 days ago" needs an actual date relative to today to be a runnable test case.
4. Pair each boundary value with the expected result per the spec, including which side of the
   boundary is valid (is the max itself inclusive or exclusive?) — this is exactly the detail
   most likely to be ambiguous or wrong in the spec, so flag it if unclear rather than assuming.

## Output format

```markdown
## Boundary values: <input name> (valid range: 1–100)

| Value | Position | Expected result |
|-------|----------|-------------------|
| 0 | min - 1 | Rejected |
| 1 | min | Accepted |
| 2 | min + 1 | Accepted |
| 99 | max - 1 | Accepted |
| 100 | max | Accepted |
| 101 | max + 1 | Rejected |
```

## Edge cases

- Boundary is open-ended (no documented maximum): say so rather than inventing an arbitrary
  upper bound, and suggest the spec needs one defined.
- Boundary involves floating-point values: note that exact "one unit above/below" isn't always
  well-defined for floats, and use the smallest meaningful increment for the domain instead
  (e.g. one cent for currency, not an arbitrary epsilon).
