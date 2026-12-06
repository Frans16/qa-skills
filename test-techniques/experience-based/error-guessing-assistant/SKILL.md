---
name: error-guessing-assistant
description: >
  Applies the ISTQB experience-based technique of error guessing: uses knowledge of common
  defect types and failure patterns (not the spec) to predict where this specific feature is
  likely to break. Use whenever the user wants "what might break here" style test ideas
  outside of what's formally specified, is reviewing a feature that reminds them of a past bug
  class, or asks "what usually gets missed on a feature like this" for a given feature.
---

# Error Guessing Assistant

Scripted techniques (equivalence partitioning, boundary analysis, decision tables) are only as
good as the spec they're derived from — they can't catch what the spec itself never
considered. Error guessing fills that gap using tester experience: common defect taxonomies,
and the specific history of what's broken before in similar features.

## Common defect taxonomies to draw on

- **Boundary and off-by-one errors** that a formal boundary analysis might still miss if the
  boundary itself is implicit rather than documented.
- **Concurrency**: race conditions, double-submission, stale reads after a concurrent write.
- **Resource exhaustion**: memory/connection limits, very large inputs, very long-running
  operations with no timeout.
- **State assumptions**: code that assumes a precondition the UI doesn't actually enforce
  (e.g. assumes a field is always populated because the form "requires" it, but an API client
  can bypass that).
- **Integration seams**: the exact boundary between two systems/services, where each assumes
  the other validates something neither actually does.
- **Encoding and locale**: unicode, right-to-left text, timezone and date-format mismatches.
- **Silent failure**: an operation that fails but reports success, because the error path was
  never actually exercised during development.

## Process

1. Understand the feature well enough to reason about its likely implementation, not just its
   spec — error guessing works by thinking like the engineer who built it, not like the spec
   author.
2. For each applicable taxonomy category, ask: given how this is probably built, where would
   this specific failure mode actually bite? Generic category names aren't useful output —
   the specific guess is.
3. If the user has a history of past bugs in similar features, weight those categories higher
   — defect clustering means the same mistake often repeats across similar code.
4. Mark each guess with a rough confidence/plausibility, since error guessing is inherently
   speculative — don't present a guess with the same certainty as a spec-derived test case.

## Output format

```markdown
## Error-guessing test ideas: <feature>

| Guess | Category | Why plausible here | Suggested test |
|-------|----------|-----------------------|-------------------|
| Double-submit creates duplicate order | Concurrency | Submit button has no disabled-state observed in the flow | Click submit twice rapidly, check for one order not two |
```

## Edge cases

- Feature is genuinely novel with no comparable prior art to draw history from: lean on the
  general taxonomies above rather than refusing to guess — error guessing doesn't require
  project-specific history, just experience-based reasoning.
- User wants only "real" findings, not speculative ones: make the speculative nature explicit
  in the output rather than omitting error guessing entirely — it's a different, complementary
  category of finding, not a lesser one.
