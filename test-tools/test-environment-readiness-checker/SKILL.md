---
name: test-environment-readiness-checker
description: >
  Validates a test environment against entry criteria before test execution starts — the
  environment-and-tooling half of ISTQB test implementation. Use whenever the user is about to
  start a test cycle and wants a go/no-go check on the environment, asks "is the environment
  ready for testing", has had testing blocked by environment issues before and wants a
  checklist to avoid repeating it, or needs to confirm test data and access are actually in
  place before execution begins.
---

# Test Environment Readiness Checker

Environment issues are one of the most common causes of lost testing time, and they're almost
entirely preventable with a checklist run *before* execution starts rather than discovered
mid-cycle. The cost of checking readiness is minutes; the cost of discovering a missing access
grant on day one of a tight test cycle is the whole cycle's buffer.

## Process

1. Confirm the build/deployment under test is the one actually intended — a surprising number
   of "the bug doesn't reproduce" reports trace back to testing against the wrong version.
2. Confirm test data exists and is in the right state (not stale, not already consumed by a
   previous test run, representative of what's needed) — flag if test data provisioning is
   manual and could be a bottleneck.
3. Confirm access and credentials: accounts with the right roles/permissions actually exist
   and work, third-party sandbox/mock credentials are valid and not expired.
4. Confirm environment parity with what matters for this test cycle — if the feature depends
   on a specific config, integration, or feature flag state, confirm it's actually set, don't
   assume default config matches intent.
5. Confirm monitoring/logging access needed for debugging failures is available to the testers
   before execution starts, not requested reactively after the first blocker.
6. Produce a clear go/no-go, not just a checklist with unchecked boxes left for someone else to
   interpret.

See `references/readiness-checklist.md` for the itemized checks under each step above —
skip items that don't apply to this environment/cycle rather than padding the report with
irrelevant ones.

## Output format

```markdown
## Environment readiness: <scope/cycle>

| Check | Status | Notes |
|-------|--------|--------|
| Correct build deployed | Ready | v2.4.1 confirmed on staging |
| Test data provisioned | Not ready | Needs seeding — blocking |
| Test accounts valid | Ready | |
| Third-party sandbox access | At risk | Credentials expire in 2 days |
| Feature flags set correctly | Ready | |

**Verdict:** Go / No-go / Go with noted risk
**Blocking items:** <list, or none>
```

## Edge cases

- Some checks can't be verified directly (no access to confirm a third-party credential is
  valid): say so explicitly as "unverified" rather than marking it Ready on assumption.
- Environment is shared with other teams and could change underneath the test cycle: flag
  that as an ongoing risk, not a one-time check, and suggest how the team would notice if it
  changed.
