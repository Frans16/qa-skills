---
name: api-test-generator
description: >
  Generates automated API test suites (request/response assertions, status codes, schema
  validation, auth checks) from an OpenAPI/Swagger spec, a Postman collection, or a captured
  HAR file. Use whenever the user wants automated tests for an API endpoint or service,
  pastes an OpenAPI spec and asks for tests, says "generate API tests", "write tests for
  this endpoint", or wants to turn a Postman collection into a runnable test suite. Not for UI
  flows — see e2e-test-scaffolder for that.
---

# API Test Generator

API tests catch contract breaks before a UI test would even notice — a field silently
dropped from a response, a status code quietly changed from 200 to 201. Generate tests that
assert the actual contract (schema, status, required headers, auth enforcement), not just
"the request didn't throw."

## Inputs this skill expects

- The API definition: an OpenAPI/Swagger spec, a Postman collection export, or a HAR capture
  of real requests/responses.
- The target test framework/language, if the user has a preference (defaults to a runner
  appropriate to the project's existing stack if one is visible in the repo — e.g. Jest +
  supertest for a Node API, pytest + requests/httpx for a Python one).
- Auth mechanism (API key, bearer token, OAuth) and how to supply test credentials — never
  hardcode a real secret into generated test code; use an env var placeholder instead.

## Process

1. Parse the spec/collection/capture to enumerate endpoints, methods, parameters, and
   documented response schemas.
2. For each endpoint, generate:
   - A happy-path test asserting status code and response schema match the spec.
   - At least one negative test per endpoint with required parameters (missing/invalid
     parameter → expected error status, not a 500).
   - An auth test if the endpoint requires it (no token → 401; wrong scope → 403).
3. Where the spec defines a response schema, assert against it structurally (types and
   required fields), not just that specific example values match — overly literal assertions
   break on any legitimate response change.
4. Group generated tests by resource/endpoint, matching the project's existing test file
   layout if one exists in the repo (check for an existing `tests/` or `__tests__/` convention
   before inventing a new one).
5. Flag any endpoint in the spec with no documented error responses — that's a spec gap, not
   something to silently skip.

## Output format

Generate actual runnable test files in the chosen framework, not pseudocode. Use
`scripts/openapi_to_cases.py` as a starting point for OpenAPI specs — it extracts
endpoint/method/schema tuples into a structured list you can iterate over when writing test
files, instead of re-parsing the spec by hand each time.

## Edge cases

- Spec has no example values for request bodies: generate minimal valid payloads from the
  schema's required fields and types, and say so, since these are synthetic, not realistic
  data — the user may want to swap in real fixture data.
- Captured HAR file contains real auth tokens or PII: strip/redact them before using the
  capture as a fixture, and tell the user you did so — never write a real token into a
  generated test file.
