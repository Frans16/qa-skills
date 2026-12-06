---
name: state-transition-test-designer
description: >
  Applies the ISTQB state transition testing technique: models a feature as states and valid
  transitions between them, then derives tests for valid transitions, invalid transition
  attempts, and state coverage. Use whenever a feature has a clear lifecycle or status field
  (order status, account state, approval workflow, a wizard with steps), the user asks for
  "state transition testing" or "test every status change", or wants to verify a status
  field can't be forced into an invalid transition.
---

# State Transition Test Designer

Bugs in stateful features are rarely in any single state, they're in the transitions —
an order that can be canceled after it's already shipped, a session that doesn't actually
invalidate on logout. A state diagram makes every transition explicit, including the ones
that should be impossible, which is exactly what needs testing deliberately, not just the
happy-path sequence.

## Process

1. Enumerate every distinct state the entity can be in (from the spec, or by asking if it's
   not documented — don't invent states that don't exist in the real system).
2. Enumerate every valid transition between states, and what triggers it (a user action, a
   timeout, a system event).
3. Derive invalid transitions by elimination: any (state, action) pair not in the valid
   transition list is one the system should reject or ignore — these are the test cases most
   often skipped, and most valuable.
4. Generate test cases for:
   - Each valid transition, confirming it succeeds and lands in the correct resulting state.
   - A representative sample of invalid transition attempts, confirming they're rejected
     (not silently ignored with no feedback, unless that's the documented behavior).
   - At least one multi-step sequence exercising a realistic full lifecycle path.
   - State reached via an unexpected path (e.g. two transitions firing concurrently) if
     concurrency is plausible for this entity.
5. Check for unreachable or terminal states the spec didn't intend — a state with no outgoing
   transition that isn't meant to be terminal is itself a design defect to flag.

## Output format

```markdown
## State model: <entity name>

States: Draft, Submitted, Approved, Rejected, Canceled

| From | Action | To | Valid? |
|------|--------|----|--------|
| Draft | submit | Submitted | Valid |
| Submitted | approve | Approved | Valid |
| Approved | cancel | Canceled | Valid |
| Approved | submit | — | Invalid — should be rejected |

## Test cases
| ID | Scenario | Steps | Expected result |
|----|----------|-------|-------------------|
| TC-1 | Valid: submit then approve | ... | Status = Approved |
| TC-2 | Invalid: approve an already-Approved item | ... | Rejected, status unchanged |
```

## Edge cases

- State machine has parallel/independent sub-states (e.g. payment status and fulfillment
  status tracked separately): model them as separate state machines rather than one combined
  one, unless their interaction is itself part of what needs testing.
- No formal spec of valid transitions exists: derive the model from documented behavior/UI,
  and explicitly mark inferred transitions as needing confirmation from whoever owns the logic.
