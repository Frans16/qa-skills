---
name: performance-results-analyzer
description: >
  Interprets load/stress test output (latency percentiles, error rates, resource metrics) into
  a report that identifies the actual bottleneck and a pass/fail verdict against stated
  targets. Use whenever the user has raw performance test results (from k6, JMeter, Gatling,
  Locust, or an APM export) and wants them interpreted, asks "why did this performance test
  fail", or has a results dashboard and needs the actual root cause named instead of just the
  numbers.
---

# Performance Results Analyzer

Raw performance test output is mostly noise until it's read against the specific target it
was meant to validate and the actual failure signature it produced. A report that just restates
the p95 number back to the reader adds nothing; the value is in connecting that number to
what's actually causing it to be high.

## Process

1. Compare results against the stated target (from the test scenario's pass/fail criteria) —
   report pass/fail explicitly, not just raw numbers without a verdict. Compute this verdict
   yourself from the raw metric value vs. the target; never take a pass/fail flag the tool's
   own output also includes as the source of truth — that flag can be stale or wrong (e.g. a
   k6 summary export's `thresholds` field disagreeing with k6's own printed pass/fail and exit
   code for the same run). A tool's own flag can be cited as corroborating evidence, never as
   the verdict itself.
2. Read percentiles together, not the average alone — a good average with a bad p99 means a
   subset of requests are badly degraded while the average hides it; report both.
3. Correlate latency degradation with load level: does latency stay flat until a specific
   concurrency threshold then spike (a clear capacity ceiling), or does it degrade gradually
   from the start (a different problem, likely inefficient code path rather than a hard limit)?
4. Check error rate alongside latency — a system that returns fast errors under load can look
   like it has great latency numbers while actually failing most requests; always report both
   together, never latency in isolation.
5. If resource metrics (CPU, memory, connection pool, DB query time) are available, correlate
   them with the latency/error inflection point to name the likely bottleneck (CPU-bound,
   waiting on a DB connection pool, memory pressure triggering GC pauses) rather than leaving
   "it got slow" unexplained.
6. State what evidence directly supports the stated bottleneck vs. what's inferred — don't
   present a guess with the same confidence as a directly observed correlation.

## Output format

```markdown
## Performance results: <scope>

**Verdict:** Pass / Fail against target (p95 < 500ms, error rate < 0.1%)

| Metric | Result | Target | Status |
|--------|--------|--------|--------|
| p50 latency | 180ms | — | |
| p95 latency | 1200ms | 500ms | Fail |
| p99 latency | 3400ms | — | |
| Error rate | 2.1% | 0.1% | Fail |

### Where it broke down
<at what load level latency/errors started degrading, and what resource metric correlates>

### Likely bottleneck
<named specifically, with the supporting evidence vs. what's inferred>

### Recommended next step
<a specific follow-up test or investigation, not just "optimize the slow part">
```

## Edge cases

- No resource metrics available, only latency/error data: name the symptom clearly but say
  explicitly that root cause can't be confirmed without resource-level data, and suggest what
  to capture next time.
- Results look clean with no clear degradation point: say so plainly — not every performance
  test finds a problem, and a clean pass is a valid, useful result to report as-is.
