---
name: model-based-test-generator
description: >
  Applies ISTQB model-based testing: builds a formal model (state machine, decision table, or
  flow graph) of a system's expected behavior, then systematically derives test cases that
  achieve defined model coverage (all states, all transitions, all paths up to a bound). Use
  whenever the user wants systematic, repeatable test generation from a behavioral model
  rather than ad hoc case writing, asks "can we do model-based testing for this system", or has a
  complex stateful system where manually enumerated test cases keep missing paths.
---

# Model-Based Test Generator

Manually enumerated test cases reflect whatever the author happened to think of; a model
makes the full space of expected behavior explicit first, so test generation becomes a
mechanical traversal of that model rather than a creative exercise prone to blind spots. This
is the most structured of the test-techniques skills here — most valuable for complex,
stateful systems where state-transition testing alone doesn't capture enough of the behavior
(e.g. a system with many interacting state variables, not just one status field).

## Process

1. Build the model first, from the actual specified/observed behavior — this is usually a
   state machine (states + transitions + guards/conditions on each transition) for stateful
   systems, or a flow graph for process-oriented logic. Don't skip straight to test cases; an
   implicit mental model produces the same blind spots manual case-writing already has.
2. Validate the model against the spec/system before generating tests from it — a wrong model
   generates systematically wrong tests that all look internally consistent, which is a worse
   failure mode than an obviously incomplete manual list.
3. Choose a coverage criterion explicitly: state coverage (every state reached at least once),
   transition coverage (every transition exercised at least once — the more common target), or
   path coverage up to a bounded length (every transition pair, or every path up to N steps,
   for high-risk systems where transition coverage alone misses interaction effects).
4. Derive the minimum test suite achieving the chosen coverage criterion — state the coverage
   percentage achieved and what the criterion does and doesn't guarantee (transition coverage
   doesn't guarantee every path through the system, for instance).
5. For guarded transitions (a transition only valid under certain conditions), derive the
   condition values the same way boundary/equivalence techniques would, rather than picking an
   arbitrary single value per guard.

## Output format

```markdown
## Model: <system>

**Model type:** State machine / flow graph
**Coverage criterion:** Transition coverage

### States
...

### Transitions (with guards)
| From | Event | Guard | To |
|------|-------|-------|----|

## Derived test cases (achieving <criterion>)
| ID | Path | Expected end state |
|----|------|------------------------|

**Coverage achieved:** <e.g. 100% transition coverage, 14/14 transitions>
**What this does not guarantee:** <e.g. doesn't cover multi-step path interactions between unrelated transitions>
```

## Edge cases

- System behavior is too simple to warrant a formal model (a handful of states, no complex
  guards): say so, and point to the lighter `state-transition-test-designer` skill instead —
  model-based testing's overhead isn't justified for small state spaces.
- Model and real system diverge once testing begins (an undocumented transition is discovered):
  treat that as a finding in itself (a spec/model gap) and update the model before continuing
  generation, rather than testing against a model already known to be wrong.
