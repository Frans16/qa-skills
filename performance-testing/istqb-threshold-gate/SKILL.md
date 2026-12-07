---
name: istqb-threshold-gate
description: >
  Validates a designed performance test scenario against ISTQB CTFL-PT workload-phase and
  threshold rules before any test script is generated from it. Use after a performance test
  scenario has been designed and before any test script is generated, to validate it against
  ISTQB CTFL-PT workload-phase and threshold rules.
---

# ISTQB Threshold Gate

A scenario that looks complete can still describe the wrong workload shape for its stated
test type, or carry no real pass/fail threshold at all. Generating a test script from either
produces a script that runs cleanly and proves nothing: a "spike" test with a gradual ramp
never actually spikes the system, and a scenario with "see what happens" instead of a
threshold can never produce a verdict. This skill is the gate before that happens: it either
hands the scenario back unchanged, or halts and names the specific ISTQB rule the scenario
fails — never a generic "this doesn't look right."

This skill is tool- and vendor-agnostic. It knows nothing about k6, JMeter, Gatling, or any
specific scripting target. Its only job is checking a scenario against workload-phase and
threshold rules (or halting with the specific rule that failed); the downstream consumer
described here is a k6 Script Generator outside this repo, which is not invoked by this
skill.

## Inputs

A scenario arrives in the output shape produced by `performance-test-scenario-generator`:

```markdown
## Performance test scenario: <scope>

**Type:** Load / Stress / Soak / Spike
**Target metrics:** p95 < 500ms, throughput 200 req/s, error rate < 0.1%

### Request mix
| Endpoint | % of traffic | Think time |
|----------|----------------|--------------|

### Ramp profile
<e.g. ramp to 200 users over 5 minutes, hold for 30 minutes>

### Pass/fail criteria
- ...

### Data/environment prerequisites
<realistic data volume, warm cache state, isolated environment to avoid noisy-neighbor skew>
```

The scenario must carry a traffic label (`measured`/`estimated`) and an environment flag
(`staging`/`production`) for the gate to pass. The shape above has no dedicated field for
either flag today — when there's no dedicated field, the gate reads them from the free-text
`### Data/environment prerequisites` section instead. Whichever way they're stated, both
must be read from the input and passed through untouched (see Process).

## Process

1. **Identify the stated test type first.** Read the `**Type:**` field. Everything that
   follows is checked against the phase rule for that specific type — never a generic
   "does this look reasonable" pass.

2. **Apply the phase rule matching the stated type:**
   - **Load** — the ramp profile must show ramp-up, a steady-state hold, and ramp-down, and
     the steady-state must sit at or near the target load stated in `**Target metrics:**`.
     A ramp profile with no distinct hold phase, or a hold at a load far from the stated
     target, fails this rule.
   - **Stress** — the ramp profile must show a progressive increase that continues past the
     expected peak until the system fails or degrades, not a ramp that stops at or just
     below peak. A profile that ramps to peak and holds (a load-test shape) fails this rule.
   - **Soak** — the ramp profile must hold steady-state at a moderate load for a duration
     substantially longer than a load test's hold — long enough to surface a slow leak
     (memory growth, connection pool exhaustion) that a short hold cannot reveal. A soak
     scenario with a steady-state hold comparable to or shorter than a typical load-test
     hold fails this rule; there is no fixed minute threshold, but a hold on the order of a
     load test's (single-digit minutes) is never long enough to be a soak.
   - **Spike** — the ramp must show a sudden, sharp jump to the peak level, not a gradual
     ramp over minutes. A scenario labeled spike but described with a smooth or multi-minute
     ramp-up fails this rule regardless of how short the overall test is.

3. **Every scenario, regardless of type, must carry an explicit pass/fail threshold.** The
   `### Pass/fail criteria` section must state concrete numeric targets (e.g. a latency
   percentile and an error-rate ceiling). "See what the results look like," "we'll decide
   after the run," or an empty/vague criteria section fails this rule — never invent a
   threshold to fill the gap, and never pass a scenario through with the gap silently left
   in place.

4. **Measured/estimated and environment flags must pass through unchanged.** The scenario's
   traffic-profile label (`measured`/`estimated`) and environment flag (`staging`/
   `production`) must appear unchanged in the output, whether they're stated in a dedicated
   field or in the free-text `### Data/environment prerequisites` section. Never drop it,
   soften it, or re-derive it — it is a pass-through obligation, not something this skill
   re-evaluates.

5. **One halt covers every failed rule at once.** If a scenario fails more than one rule
   (e.g. wrong ramp shape and no explicit threshold), report all of them together in a
   single halt, each naming its own specific ISTQB rule — don't halt on the first one found
   and leave the rest undiscovered for a later pass.

6. **A scenario that passes every rule is handed back exactly as given, with one fixed
   prefix line.** Prefix the unchanged scenario with exactly one line: "Gate passed —
   scenario carried through unchanged." Do not add any other commentary, do not ask the
   user to confirm something already stated, and do not reformat the scenario itself —
   downstream consumption depends on the scenario being unchanged after that one line.

## Output format

Exactly one of these two forms — never a third, hybrid form:

**Pass** (every rule satisfied):

Prefix the scenario with exactly this one line, then return the scenario exactly as given,
unchanged: "Gate passed — scenario carried through unchanged." Do not add any other new
sections or commentary.

**Halt** (one or more rules failed):

```markdown
## ISTQB threshold gate: failed

The following ISTQB rule(s) failed:

1. <specific rule name, e.g. "Spike workload-phase rule"> — <what the scenario shows vs.
   what the rule requires>
   **Needed from you:** <the specific question that resolves this failure, e.g. "which
   number is authoritative: target metrics or pass/fail criteria?">
2. <next failed rule, if any>
   **Needed from you:** <...>

Everything else in the scenario is usable as-is.
```

## Edge cases

- **Test type not one of load/stress/soak/spike, or not stated at all** — halt and ask which
  of the four recognized types the scenario is meant to be; never guess which phase rule to
  apply to an unrecognized or unstated type.
- **Scenario mixes characteristics of two test types** (e.g. labeled "spike" but also
  describes a long steady-state hold more typical of soak, or labeled "load" but ramps past
  peak until failure like a stress test) — state the ambiguity explicitly in the halt (name
  both types the description resembles and why), rather than silently picking one type's
  rule to check against.
- **Threshold is present but clearly not tied to the stated target metrics** (e.g. target
  metrics state p95 < 500ms but pass/fail criteria state a different, unrelated number with
  no explanation) — halt and ask which number is authoritative; don't silently prefer one.
- **Scenario omits the measured/estimated or environment flag entirely** — whether that's
  no dedicated field and no mention in `### Data/environment prerequisites`, or a
  prerequisites section that doesn't clearly state it — treat this the same as any other
  missing required field: halt and ask for it, since this skill cannot invent the flag any
  more than it can invent a threshold, and never infer it from other context.
