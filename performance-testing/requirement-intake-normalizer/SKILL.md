---
name: requirement-intake-normalizer
description: >
  Normalizes a raw performance test requirement into a complete, structured form, or halts
  and asks specific follow-up questions when something required is missing or ambiguous. Use
  whenever a user hands over a performance test requirement (endpoint, target load, SLA)
  before any test scenario is designed, to check it's complete before anything downstream
  relies on it.
---

# Requirement Intake Normalizer

A performance test scenario is only as good as the requirement it's built from. A scenario
designed against a requirement with a silently-invented SLA, an untagged traffic guess, or a
missing environment detail produces a test that looks rigorous but validates the wrong thing.
This skill is the gate before that happens: it either hands back a requirement that covers
every required field, or it stops and asks exactly what's missing — never a generic "please
provide more info", and never a value it made up to fill a gap.

This skill is tool- and vendor-agnostic. It knows nothing about k6, JMeter, Docker, or any
specific dashboard. Its only job is turning a raw requirement into a normalized one (or a
halt with specific questions); the only downstream consumer described here is
`performance-test-scenario-generator`, which is not invoked by this skill.

## Inputs

A raw requirement can arrive as freeform prose, a filled-in template, or a mix of both. The
required fields are:

- **Target endpoint(s), method, and auth** — what's being tested and how a caller
  authenticates against it.
- **Business context** — what this endpoint/flow is for and why it matters (helps judge
  whether the SLA and traffic profile make sense for its role).
- **Traffic profile, tagged `measured` or `estimated`** — a number with no tag is not usable
  as-is (see Process).
- **SLA target** — latency percentile(s) (typically p95 and/or p99) and a maximum error rate.
- **Test objective** — what the test is meant to validate (e.g. release readiness, capacity
  planning, regression check after a specific change).
- **Environment** — staging or production, and whether it's sized/configured like production.
- **Data/cache state** — realistic data volume and warm vs. cold cache, since this materially
  changes results.
- **Known constraints** — rate limits, WAF rules, or other throttling that could cap
  measured throughput independent of the system under test. "None known" is an acceptable
  answer; a silent gap is not.
- **Duration and urgency** — how long the test should run and any deadline driving it.

### Endpoint input formats

Endpoints may arrive in any of three formats, and must all normalize to the same structure
(method, path, auth requirement) in the output:

1. **OpenAPI/Swagger spec** — extract method, path, and security scheme per operation.
2. **Postman collection** — extract method, URL, and auth block per request.
3. **Manual list** — take method/path/auth as stated; if auth isn't stated for a manual
   entry, treat it as missing and ask (don't assume "no auth").

## Process

1. **Normalize-or-halt, no third outcome.** Read the full requirement against the field list
   above. If every field is present and unambiguous, output a normalized requirement. If
   anything is missing or ambiguous, halt and output a list of specific questions — one per
   missing/ambiguous field. Never produce a partial normalized requirement with invented
   values standing in for gaps, and never ask a generic "can you give me more details"
   instead of naming the exact field.
2. **Measured vs. estimated tagging is mandatory, not inferred.** If a traffic number appears
   without an explicit "measured" or "estimated" label (e.g. "around 500 concurrent users",
   "we expect roughly 400 req/min"), do not guess which one it is based on phrasing. Halt and
   ask the user to confirm whether the figure comes from real traffic/analytics data or is a
   projection. Only normalize the traffic profile once it's tagged either way.
3. **SLA must be concrete.** A stated objective like "it should be fast" or "handle the load
   fine" is not an SLA. If no latency percentile target and/or error rate ceiling is given,
   halt and ask for it specifically — name "p95/p99 latency target" and "maximum acceptable
   error rate" as the two things needed, not "SLA info" generically.
4. **Normalize endpoint format regardless of source.** Whether the endpoint(s) came from an
   OpenAPI spec, a Postman collection, or a manual list, emit the same endpoint structure
   (method, path, auth requirement) in the output so the downstream consumer never has to
   branch on input format.
5. **Known constraints need an explicit answer, not silence.** If the requirement doesn't
   mention rate limits, WAF, or other throttling, don't assume "none" — ask. An explicit
   "none known" from the user is fine and normalizes as such; an unaddressed gap is not.
6. **One halt message covers all gaps.** If multiple fields are missing or ambiguous at once,
   ask about all of them together in a single halt response, each as its own specific
   question — don't dribble out one question per turn.

## Output format

Exactly one of these two forms — never a third, hybrid form:

**Normalized requirement** (all fields covered):

```markdown
## Normalized performance test requirement: <scope>

**Endpoint(s):**
| Method | Path | Auth required |
|--------|------|----------------|

**Business context:** <why this endpoint/flow matters>

**Traffic profile:** <measured|estimated> — <the number and its source>

**SLA target:** p95 < Xms, p99 < Yms, error rate < Z%

**Test objective:** <what this test is meant to validate>

**Environment:** <staging|production>, <production-like or not>

**Data/cache state:** <volume and warm/cold cache>

**Known constraints:** <rate limits, WAF, or "none known">

**Duration/urgency:** <run length, deadline if any>

**Conflicts resolved:** <only if a spec and a manual override disagreed — see Edge cases>
```

**Halt** (anything missing or ambiguous):

```markdown
## Requirement intake: incomplete

The following is needed before this requirement can be normalized:

1. <specific missing field, phrased as a specific question — not "more info needed">
2. <next specific gap, if any>

Everything else in the requirement is usable as-is.
```

## Edge cases

- **No endpoint spec format provided at all** (no OpenAPI, no Postman, no manual list) — halt
  and ask for the endpoint(s) in any of the three accepted forms; don't guess an endpoint
  from business context alone.
- **Conflict between an uploaded spec and a manual override** — e.g. the OpenAPI spec marks an
  endpoint as requiring no auth, but the user's text says it requires a Bearer token. The
  manually-typed override wins. State this resolution explicitly in the output under
  "Conflicts resolved" so the downstream consumer and the user both see which source was
  trusted and why, rather than silently picking one.
- **Ambiguous but not strictly missing** (e.g. "staging" given with no mention of whether it's
  production-sized) — treat as a gap and ask, since data/cache state and environment parity
  materially affect whether results are usable; don't default to assuming parity.
- **User provides more than one traffic number for different time windows** (e.g. average and
  peak) — ask which one the test should target, or whether both need separate scenarios;
  don't silently pick the higher or lower number.
