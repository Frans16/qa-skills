---
name: security-test-case-generator
description: >
  Generates defensive security test cases for a feature, scoped to OWASP Top 10 categories
  actually relevant to it (auth, input validation, access control, data exposure). Use
  whenever the user wants security test coverage for a login flow, form, API, or file upload
  feature, asks "what security test cases does this feature need", or wants to check for common
  vulnerability classes before a feature ships. Defensive/authorized testing only — for exploit
  development or offensive engagement work, use a dedicated pentesting workflow instead.
---

# Security Test Case Generator

Security defects are the ones functional testing systematically misses, because functional
tests check that the system does what it's supposed to, not what it does when someone
deliberately tries to make it do something else. This skill generates the "someone tries to
break this on purpose" test cases, scoped to the feature actually in front of it, not a
generic unscoped OWASP checklist.

## Scoping first

Not every OWASP category applies to every feature. A read-only public content page doesn't
need the same test cases as a login form or file upload. Identify which categories are
actually relevant to the feature's surface before generating cases — generating all ten
categories regardless of relevance produces noise that gets ignored.

## Relevant categories to check against

- **Broken access control** — can a user reach data/actions beyond their role by direct
  URL/API access, not just through the UI's own navigation?
- **Injection** — does any input reach a query, command, or template without proper
  handling? (Test with injection-pattern strings, not to exploit a live system, but to confirm
  input is actually sanitized/parameterized.)
- **Authentication failures** — weak lockout/rate limiting, session fixation, predictable
  session tokens, password reset flow weaknesses.
- **Sensitive data exposure** — is sensitive data logged, exposed in error messages, or sent
  over the wire without proper protection?
- **Security misconfiguration** — default credentials left active, verbose error messages
  leaking stack traces/internal paths to end users.
- **File upload handling** — file type/size validation, whether uploaded files can be
  executed or served in a way that enables stored XSS.

## Process

1. Scope: identify which categories above are plausible for this specific feature.
2. For each relevant category, generate concrete test cases — not "test for injection" as a
   line item, but the specific input and the specific expected safe behavior. See
   `references/owasp-test-patterns.md` for a starting set of concrete, safe test inputs per
   category — adapt them to the feature's actual input types rather than pasting them
   unmodified.
3. Keep all generated cases strictly defensive and read-only in intent: confirming that a
   protection exists, never a case designed to actually cause damage, exfiltrate real data, or
   be run against a system without authorization.
4. Flag anything that would need credentialed/authorized testing against a real environment
   (vs. something safely testable in isolation) so the user runs it only where they have
   explicit authorization.

## Output format

```markdown
## Security test cases: <feature>

| Category | Test case | Input | Expected (safe) behavior |
|----------|-----------|-------|------------------------------|
| Access control | Non-owner attempts to view another user's record via direct API call | GET /api/orders/12345 as a different authenticated user | 403, not the record |
| Injection | Search field with SQL meta-characters | `' OR '1'='1` | Treated as literal search text, no error leaking query structure |
```

## Edge cases

- Feature has no plausible security-relevant surface (e.g. a static informational page):
  say so rather than forcing OWASP categories onto it that don't apply.
- User asks for exploit code or an actual attack payload meant to cause real damage: decline,
  and offer the defensive test-case version instead — this skill's scope is confirming
  protections exist, not building offensive tooling.
