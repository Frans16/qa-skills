---
name: test-data-generator
description: >
  Generates synthetic test data/fixtures from a schema, API model, or sample record — sized
  and shaped for a specific test's needs (valid, invalid, boundary, and bulk/volume data). Use
  whenever the user needs test fixtures for automated or manual tests, asks "generate test
  data for this schema", needs realistic-looking but non-sensitive data for a demo/test
  environment, or needs a large volume dataset to test pagination/performance at scale.
---

# Test Data Generator

Good test data matches the actual test's intent: a happy-path test needs clean valid data, a
boundary test needs values sitting exactly at the edges, and a bulk test needs realistic
volume, not ten records padded to look like a thousand. Generating generic "realistic-looking"
data without tying it to what the test actually needs produces fixtures nobody trusts.

## Process

1. Get the schema or a sample record defining the shape (field names, types, constraints).
   If only a sample is given, infer the schema but flag inferred constraints (a field that
   happens to be 5 characters in the one example isn't necessarily max-length 5).
2. Generate data matched to the test's purpose:
   - **Valid/happy-path** — realistic values respecting all stated constraints.
   - **Invalid** — deliberately violates one constraint at a time (pair with
     `equivalence-partitioning-designer` output if available, so invalid data matches actual
     partitions rather than being arbitrary).
   - **Boundary** — exact min/max/edge values (pair with `boundary-value-analysis-designer`).
   - **Bulk/volume** — enough records to actually exercise pagination, sorting, or load
     behavior, not a token handful.
3. Never generate data that looks like real PII, even synthetically — use clearly fictional
   names/values, and never reuse real captured data containing actual user information without
   it being explicitly provided as a sanitized fixture already.
4. For relational/nested data, keep referential integrity across generated records (a foreign
   key in a generated order record should point to an actually-generated customer record), so
   the fixture is usable as-is rather than needing manual stitching.
5. Output in the format the test actually consumes (JSON, CSV, SQL insert statements, a
   fixture file in the project's existing format) — check for an existing fixtures convention
   in the repo before inventing a new one.

## Output format

Produce the actual data file/fixture, not a description of it. Include a short header comment
(if the format allows one) noting what each data set is for: "10 valid records, 5 boundary
records (min/max length name field), 3 invalid records (missing required email)."

## Edge cases

- Schema has fields requiring real-world consistency (e.g. a valid-format but fake email, a
  phone number matching a real area code format) — generate structurally valid fakes, not
  nonsense strings that would fail basic format validation unrelated to what's being tested.
- Volume request is very large (100k+ records): generate a representative sample plus a
  script/generator function to produce the full volume programmatically, rather than
  inlining the entire dataset.
