---
name: bug-report-writer
description: >
  Converts a raw bug description, console/error log dump, or screen recording transcript into
  a structured, reproducible bug report (steps to reproduce, expected vs actual, severity,
  environment, evidence). Use whenever the user pastes an error, a stack trace, or a messy
  description of something broken and wants it turned into a filable bug ticket, says "write a
  bug report from this", "why is this erroring, make a ticket", or has found a bug during
  exploratory/manual testing and needs it documented before filing.
---

# Bug Report Writer

A bug report's only job is to let someone who didn't witness the bug reproduce it. A report
that skips a step, assumes undocumented context, or conflates "what I think is happening"
with "what I actually observed" wastes the time of whoever picks it up — they either can't
reproduce it, or they reproduce the wrong thing. Write reports a stranger on the team could
act on without needing to ask a clarifying question first.

## Inputs this skill expects

- Whatever the user has: a description, a log/console dump, a screenshot, a recording
  transcript. Work with partial information rather than blocking on a complete report — but
  mark what's missing instead of inventing it.
- Environment info if available (browser/OS/app version, which environment — staging/prod).
  If genuinely unknown, say "not captured" rather than guessing a default.

## Process

1. Separate observation from inference. "Clicking submit shows a blank screen" is an
   observation; "the API call is probably timing out" is a hypothesis — label it as one, in
   a distinct section, never presented as a fact.
2. Reconstruct steps to reproduce as a numbered, minimal sequence — strip anything
   incidental to triggering the bug (e.g. unrelated clicks mentioned in passing), but don't
   compress away a step that might actually be load-bearing for reproduction.
3. State expected result (what should have happened, from the spec/common sense) vs actual
   result (what did happen), as two distinct lines — never merge them into one vague
   complaint sentence.
4. Assign severity based on user/business impact (data loss or security > broken core flow >
   degraded but workable > cosmetic), not on how annoying the bug was to encounter.
5. Extract concrete evidence from any log/stack trace given — quote the actual error line,
   don't paraphrase it, and note the timestamp/request ID if present for correlation.
6. If information needed for reproduction is missing (exact input value, exact timing), mark
   it as an open question in the report rather than silently omitting the field.

## Output format

```markdown
## Bug: <short, specific title — not "login broken", but "login fails with 500 when password contains '&'">

**Severity:** Critical / High / Medium / Low
**Environment:** <app version, browser/OS, environment>
**Reported by:** <if known>

### Steps to reproduce
1. ...
2. ...

### Expected result
...

### Actual result
...

### Evidence
<exact quoted error/log lines, screenshot reference>

### Hypothesis (unconfirmed)
<only if the user offered a theory — clearly separated from the observed facts above>

### Open questions
<anything needed to fully reproduce or diagnose, that wasn't available>
```

## Edge cases

- Only a log dump, no description of what the user was doing: reconstruct as much context as
  the log allows (timestamps, request path, user action implied by the endpoint hit), and
  mark the rest as an open question rather than fabricating a user action.
- Multiple distinct bugs described together: split into separate reports — a report bundling
  two unrelated bugs makes both harder to triage and close.
