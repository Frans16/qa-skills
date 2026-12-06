# OWASP test patterns

Concrete, safe-to-run test inputs for each category in SKILL.md. Use these as a starting
set, not an exhaustive one — adapt to the feature's actual input types, and never use a
pattern to cause real damage or run it against a system without authorization.

## Broken access control

- Direct object reference: request another user's record by ID while authenticated as a
  different user (`GET /api/orders/12345` as a user who doesn't own order 12345).
- Horizontal privilege check: same role, different account — can user A reach user B's data?
- Vertical privilege check: lower-privilege role calls an endpoint meant for a higher one
  (a standard user hits an admin-only API path directly, bypassing the UI that hides it).
- Forced browsing: guess or increment a resource URL/ID that isn't linked anywhere in the UI.
- Method override: same endpoint with a different HTTP verb (`DELETE`/`PUT` instead of `GET`)
  from a role that should only read.

## Injection

- SQL: `' OR '1'='1`, `'; DROP TABLE users; --`, `1 OR 1=1` — expect literal treatment, no
  query-structure error leaked back.
- NoSQL: `{"$ne": null}` or `{"$gt": ""}` in a field a NoSQL query might interpolate directly.
- Command injection: `; ls -la`, `$(whoami)`, `` `id` `` in any field that could reach a shell
  call.
- Template injection: `{{7*7}}`, `${7*7}` in fields rendered through a template engine —
  expect the literal string back, not `49`.
- LDAP injection: `*)(uid=*))(|(uid=*` in a field that queries a directory service.

## Authentication failures

- Lockout: submit N+1 wrong passwords and confirm the account locks or rate-limits rather
  than allowing unlimited attempts.
- Session fixation: capture a session token before login, confirm it's invalidated/rotated
  after successful login rather than reused.
- Token predictability: request two session tokens back to back and confirm they aren't
  sequential or otherwise derivable from each other.
- Password reset: confirm the reset token expires, is single-use, and isn't guessable
  (not a short numeric code with no rate limit).
- Credential stuffing surface: confirm a login failure response doesn't reveal whether the
  username or the password was the wrong part ("invalid username" vs "invalid password").

## Sensitive data exposure

- Error verbosity: trigger a 500 (malformed input, wrong content-type) and confirm the
  response doesn't include a stack trace, internal file path, or query text.
- Logging: confirm passwords, tokens, and full payment/PII fields aren't written to
  application logs in plaintext.
- Transport: confirm sensitive endpoints are HTTPS-only and reject a plain HTTP attempt
  rather than silently degrading.
- Response over-fetch: confirm an API response for a list/detail view doesn't include
  fields the current role shouldn't see (internal flags, other users' emails) even if the
  UI doesn't render them.

## Security misconfiguration

- Default credentials: confirm any admin/service account shipped with a default password
  has been changed or disabled before go-live.
- Verbose framework errors: confirm debug mode is off in the environment under test
  (a framework's default error page often leaks version numbers and internal paths).
- Exposed admin surface: confirm admin panels, debug endpoints, or API docs aren't reachable
  without authentication in the deployed environment.
- CORS: confirm the `Access-Control-Allow-Origin` response header isn't `*` on an endpoint
  that handles authenticated requests.

## File upload handling

- Type bypass: upload a file with an allowed extension but disallowed content (e.g. a
  `.jpg` that's actually an HTML/script payload) and confirm content-type is validated, not
  just the extension.
- Executable upload: attempt to upload a file type that could be served and executed
  (`.php`, `.jsp`, `.html` with embedded script) and confirm it's rejected or stored
  non-executably.
- Size/zip-bomb: upload an oversized file or a highly compressed archive and confirm a size
  limit rejects it before it's fully processed.
- Path traversal in filename: upload a file named `../../etc/passwd` or similar and confirm
  the stored path doesn't honor the traversal.
- Stored XSS via filename/metadata: upload a file whose name or embedded metadata contains
  `<script>alert(1)</script>` and confirm it's escaped wherever displayed later.
