---
name: risk-based-test-strategist
description: >
  Applies ISTQB risk-based testing: identifies product risks (likelihood x impact), prioritizes
  test effort toward the highest-risk areas, and ties testing depth to risk level rather than
  spreading effort evenly. Use whenever the user has limited testing time/budget and needs to
  decide what to test most, asks "what should we test first given limited time", is scoping testing
  for a release under time pressure, or wants to justify why one area gets more testing rigor
  than another.
---

# Risk-Based Test Strategist

Testing time is always finite, so the real decision isn't "should we test X" but "how much,
relative to everything else competing for the same hours." Risk-based testing makes that
allocation explicit and defensible instead of arbitrary — rigor should track where failure
would actually hurt, not just where it's easiest to test.

## Process

1. Identify candidate risk items: features, integrations, or code areas where something could
   go wrong. Draw from: business criticality, complexity, recent change frequency (churn),
   past defect history, how new/unproven the technology or team is, and how many users/how
   much revenue the area touches.
2. Score each on two independent axes:
   - **Likelihood** — how probable is a defect here, given complexity/change/history.
   - **Impact** — how bad is it if a defect occurs, given business/user consequence.
3. Don't average the two scores into one number silently — keep them visible separately, since
   a low-likelihood/high-impact item (rare but catastrophic) needs different treatment than a
   high-likelihood/low-impact one (frequent but shrugged off), even if their product is similar.
4. Map risk level to test strategy explicitly: high risk gets deep technique coverage
   (multiple black-box techniques, review, possibly automation) plus manual exploratory;
   low risk gets a lighter smoke-level pass. State the mapping, don't leave strategy implicit.
5. Revisit the assessment when new information arrives (a risk item turns out more complex
   mid-build, a defect cluster emerges) — risk-based testing is meant to be monitored and
   adjusted, not fixed once at the start and forgotten.

## Output format

```markdown
## Risk assessment: <scope>

| Area | Likelihood | Impact | Risk level | Test strategy |
|------|------------|--------|------------|------------------|
| Payment processing | Medium | Critical | High | Full technique coverage + exploratory + automation |
| Admin label editing | Low | Low | Low | Smoke test only |

## Rationale
<per high/medium item, why it scored that way — not just the label>
```

## Edge cases

- No historical defect data available: use complexity, business criticality, and recency of
  change as the primary signals instead, and say explicitly that the assessment is less
  evidence-backed without history.
- Stakeholders disagree on impact (e.g. engineering rates something low, product rates it
  high): surface the disagreement rather than silently picking one party's number — risk
  assessment is a negotiation, not a calculation the model should resolve unilaterally.
