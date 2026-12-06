---
name: use-case-test-designer
description: >
  Applies the ISTQB use case testing technique: derives test cases from a use case's main
  success scenario and its alternate/exception flows, so tests reflect how the system is
  actually used end-to-end rather than isolated unit behaviors. Use whenever the user has a
  use case, user journey, or multi-step workflow description and wants test cases covering it
  end-to-end, or asks "test cases from this use case" / "cover all the alternate flows".
---

# Use Case Test Designer

Other black-box techniques (equivalence partitioning, boundary analysis) test individual
inputs well but don't guarantee the pieces work together as a real user journey. Use case
testing closes that gap: it derives tests from the full interaction sequence, including every
point where the user could legitimately deviate from the main path.

## Process

1. Identify the actor(s), preconditions, and the main success scenario (the documented
   happy-path sequence of steps from trigger to goal achieved).
2. Identify every alternate flow (a valid variation that still reaches the goal, just via a
   different path) and every exception flow (something goes wrong — invalid input, a
   precondition not met, a dependency failure) at each step of the main scenario.
3. Derive one test case for the main success scenario, and at least one per distinct alternate
   and exception flow — don't collapse multiple exception flows into one generic "error case"
   test, since each represents a different point of failure with a different expected recovery.
4. Check postconditions are actually asserted, not just that the flow completed — a use case
   test that doesn't verify the end state (e.g. the order record, not just the confirmation
   screen) can pass while the real business outcome is wrong.
5. Flag any step in the use case where the expected behavior on deviation isn't documented —
   that's a spec gap surfaced by trying to write the test, not something to assume.

## Output format

```markdown
## Use case: <name>
**Actor:** ...
**Preconditions:** ...
**Goal:** ...

### Main success scenario
1. ...
2. ...

### Alternate/exception flows
| Flow | Deviates at step | Description | Expected handling |
|------|--------------------|--------------|----------------------|
| A1 | 2 | User enters a promo code | Discount applied, flow continues at step 3 |
| E1 | 3 | Payment declined | Error shown, user returned to payment step |

## Test cases
| ID | Flow | Steps | Expected result (incl. postconditions) |
|----|------|-------|-------------------------------------------|
| TC-1 | Main | ... | Order created, confirmation email sent |
| TC-2 | E1 | ... | Order not created, user sees decline message |
```

## Edge cases

- Use case is really several independent use cases bundled together: split them rather than
  writing one sprawling test set that mixes unrelated goals.
- Postcondition isn't observable through the UI (only visible in the database/API): note that
  verifying it requires a different check than the UI assertion, and say what that check is.
