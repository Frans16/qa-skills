---
name: requirements-review-facilitator
description: >
  Runs a structured static-testing review (informal review, walkthrough, technical review, or
  formal inspection per ISTQB review types) of a requirements doc, user story, or design doc —
  without executing any code. Use whenever the user wants requirements/design reviewed before
  development starts, asks "is this requirement clear enough yet", wants defects in a spec
  caught before they become expensive code defects, or needs a review checklist for a PRD,
  API contract, or architecture doc.
---

# Requirements Review Facilitator

The cheapest defect to fix is the one caught in the document, before a line of code or a
test case is written against it. Static testing exists because dynamic testing (running
code) can only find defects in what was built — it says nothing about whether what was
specified was right in the first place. This skill applies that review before build starts.

## Review types (ISTQB), pick the one matching the stakes

- **Informal review** — a quick peer read, no fixed process, low cost. Use for low-risk,
  routine specs.
- **Walkthrough** — author leads others through the document, questions raised live. Use to
  build shared understanding on a complex or ambiguous spec.
- **Technical review** — documented, led by a trained moderator or peer, focused on technical
  quality. Use when the spec affects multiple teams or has real architectural weight.
- **Inspection** — the most formal: defined roles, a checklist, metrics tracked, logged
  defects, a follow-up to verify fixes. Use for safety-critical, compliance-bound, or
  very-high-cost-of-failure specs.

Ask which weight fits if the user hasn't said — most requests default to walkthrough or
technical review; don't invoke full inspection ceremony for a two-paragraph feature flag spec.

## Process

1. Read the document for internal consistency first: do requirements contradict each other,
   or state the same thing with different numbers/thresholds in two places?
2. Check completeness: every stated goal has at least one requirement addressing it; every
   requirement is testable (has an observable, checkable outcome — "the system should be
   fast" is not testable, "the system responds within 500ms at p95" is).
3. Check for ambiguity: terms that different readers could reasonably interpret differently
   ("the user", "soon", "appropriate") — flag each with the specific alternate readings.
4. Check for missing non-functional requirements relevant to the domain (security, performance,
   accessibility, localization) if the doc is silent on them and they're plausibly relevant.
5. Log every finding with a severity (would this cause a wrong build if unaddressed, or is it
   a clarity nit) — don't flatten everything to the same weight.

## Output format

```markdown
## Review: <document name> (<review type>)

### Defects found
| # | Location | Issue | Severity | Suggested fix |
|---|----------|-------|----------|----------------|
| 1 | Section 2.3 | "fast" has no measurable threshold | Major | Define p95 latency target |

### Open questions for the author
- ...

### Not reviewed
<anything out of scope for this pass, e.g. "visual design not assessed, text only">
```

## Edge cases

- Document is still a rough draft, not meant for formal review yet: say so and offer a
  lighter informal pass instead of applying full inspection rigor to something not ready for it.
- Requirement is intentionally left flexible (a deliberate placeholder): don't flag it as a
  defect if the author says so — note it as an accepted open item instead.
