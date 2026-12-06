---
name: threat-model-lite-generator
description: >
  Produces a lightweight STRIDE-based threat model (Spoofing, Tampering, Repudiation,
  Information disclosure, Denial of service, Elevation of privilege) for a feature, to drive
  what security testing scope actually matters before writing test cases. Use whenever the
  user is designing a new feature with a trust boundary (auth, payments, user-to-user data
  sharing) and wants to know what to worry about before building, or asks "what's the threat
  model for this feature" before deciding what security tests to write.
---

# Threat Model Lite Generator

A full enterprise threat-modeling exercise is overkill for most feature work, but skipping
threat modeling entirely means security test scope gets decided by habit instead of by what
this specific feature's trust boundaries actually expose. STRIDE gives a fast, structured way
to ask "what could go wrong here" before defaulting to a generic checklist.

## STRIDE categories, applied per trust boundary

- **Spoofing** — can an entity convincingly pretend to be something/someone it isn't (a user,
  a service, a request's origin)?
- **Tampering** — can data be modified in transit or at rest by someone who shouldn't be able
  to?
- **Repudiation** — can an action be taken without a reliable record of who did it, letting
  someone plausibly deny having done it?
- **Information disclosure** — can data be exposed to someone who shouldn't see it?
- **Denial of service** — can the feature be made unavailable or degraded by a user action,
  reasonable or malicious?
- **Elevation of privilege** — can an entity gain capabilities beyond what it was granted?

## Process

1. Identify the feature's actual trust boundaries: where does data cross from one trust level
   to another (client to server, user to user, this service to a third-party API)?
2. For each boundary, walk through all six STRIDE categories and ask whether it's plausible
   here — not every category applies to every boundary, state explicitly when one doesn't
   rather than forcing a finding.
3. For each plausible threat, note its likely impact and whether an existing control already
   mitigates it (don't flag a threat as open if a mitigation is already evidently in place —
   note the mitigation instead).
4. Feed unmitigated threats directly into security test scope — this model's output should be
   directly usable as input to `security-test-case-generator`, not a standalone document that
   sits unused.

## Output format

```markdown
## Threat model: <feature>

### Trust boundaries
- Client (browser) → API server
- User A → User B (shared document access)

### STRIDE analysis
| Boundary | Threat category | Plausible? | Scenario | Existing mitigation | Test scope needed |
|----------|---------------------|--------------|-----------|----------------------|------------------------|
| User A → User B | Elevation of privilege | Yes | User A edits a doc shared as read-only via direct API call | Unclear — flag for testing | Yes |
| Client → API | Denial of service | Low | Single-user rate limiting already in place | Yes — rate limiter | No |

## Unmitigated threats to test
<direct list to carry into security test case generation>
```

## Edge cases

- Feature has no real trust boundary (purely internal, no external or cross-user data flow):
  say so, and note the threat model is minimal for this feature rather than padding it out.
- Mitigation is claimed but not verified (the user says "we have rate limiting" without
  confirming it's actually applied to this endpoint): mark it as claimed-but-unverified rather
  than treating it as confirmed.
