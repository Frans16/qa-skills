# Readiness checklist

Concrete checks under each step in SKILL.md. Use as a default itemized list, not a rigid
form — skip items that don't apply to this environment/cycle, and add items specific to the
feature under test rather than treating this as exhaustive.

## Build/deployment

- Build version/commit hash on the target environment matches what was intended for this
  cycle, not what happened to be deployed last.
- Deployment completed without errors in the deploy log, not just "the pipeline is green."
- No pending deploy/rollback in progress that could change the environment mid-cycle.
- If multiple services are involved, confirm all of them are on compatible versions, not
  just the one the feature obviously touches.

## Test data

- Required test data exists in the right state (not already consumed, not stale from a
  previous run) for every scenario the cycle needs to cover.
- Data covers the edge-case states the cycle needs (empty states, boundary values, specific
  account tiers/roles), not just a single happy-path record.
- If test data is seeded manually, confirm who owns reseeding it mid-cycle if it's consumed
  or corrupted, and how long that takes.
- Data doesn't contain real user/production data in a non-production environment.

## Access and credentials

- Test accounts exist for every role the cycle needs (not just "a test account" — the
  specific roles/permission levels under test).
- Credentials are known to work right now, not assumed valid from a prior cycle.
- Third-party/sandbox credentials (payment gateway, SSO provider, external API) are valid
  and not near expiry for the duration of the cycle.
- MFA/SSO flows needed to reach the environment are set up for whoever is testing, not
  blocking on a one-off exception request.

## Environment parity

- Configuration the feature depends on (feature flags, environment variables, A/B
  assignment) is actually set to the intended value — don't assume default matches intent.
- Integrations the feature depends on (webhooks, queues, third-party callbacks) are
  reachable from this environment, not just configured.
- Any environment-specific behavior that differs from production (mocked payment provider,
  stubbed email delivery) is known to the testers so results aren't misread as bugs.

## Monitoring and debugging access

- Testers have access to the logs/traces they'd need to debug a failure (app logs, API
  gateway logs, error tracking dashboard) before execution starts, not requested reactively.
- Alerting/monitoring that could page someone else is either expected to be quiet during
  testing or testers know who to notify before generating load/errors.

## Shared-environment risk

- If the environment is shared with other teams, confirm how testers would notice a
  change made underneath the cycle (a deploy, a data reset) — a notification channel, a
  deploy log to watch — rather than leaving it as an unstated risk.
