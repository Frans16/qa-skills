---
name: mobile-test-matrix-generator
description: >
  Generates a device/OS-version/network-condition test matrix for a mobile feature, sized to
  actual risk and usage data rather than attempting every combination. Use whenever the user
  is testing a mobile app feature and needs to decide which devices/OS versions/conditions to
  cover, asks "what should our device matrix be for this", or has limited device access and needs to
  prioritize which combinations matter most.
---

# Mobile Test Matrix Generator

The device/OS/network combination space for mobile is combinatorially enormous and testing
all of it is never the real option — the actual skill here is picking the subset that covers
real risk, the same discipline equivalence partitioning applies to input values, applied to
device/environment combinations instead.

## Dimensions to consider

- **OS version** — current, previous major, and the oldest version still meeting the app's
  stated minimum support (not just the newest, since regressions on older OS versions are a
  common and often untested gap).
- **Device form factor** — a mix of screen sizes (small phone, large phone, tablet if
  supported) since layout bugs cluster at the extremes, not the middle.
- **Network condition** — good connectivity, throttled/slow connection, and offline/airplane
  mode if the feature has any offline behavior claim.
- **OS-level interruptions** — incoming call/notification during the flow, app backgrounded
  and resumed mid-flow, low battery/low storage states if relevant to the feature.
- **Permissions state** — first-time permission prompt, previously denied, previously granted
  — especially for any feature touching camera, location, or notifications.

## Process

1. Get actual usage data if available (device/OS distribution from analytics) to weight the
   matrix toward what real users actually run, rather than an arbitrary spread.
2. Prioritize combinations by risk: anything touching native APIs (camera, biometrics,
   payments, push notifications) needs broader device coverage than a pure layout/content
   feature.
3. Build the matrix as the minimum set that covers each dimension's meaningful values at least
   once, pairing dimensions deliberately (test the oldest OS on the smallest screen together,
   rather than only testing each dimension's edge values in isolation) — this is effectively
   pairwise testing applied to the device/OS/network space.
4. Flag what's explicitly out of scope given device access constraints, rather than silently
   shrinking the matrix with no record of what was skipped.

## Output format

```markdown
## Mobile test matrix: <feature>

| Combination | OS version | Device | Network | Priority | Why |
|---------------|--------------|----------|-----------|------------|------|
| 1 | Latest iOS | Large phone | Good | High | Majority of user base |
| 2 | Min supported OS | Small phone | Throttled | High | Worst-case combination for layout + perf |
| 3 | Latest Android | Tablet | Offline | Medium | Offline claim needs at least one check |

## Out of scope (given device access)
- ...
```

## Edge cases

- No usage/analytics data available to weight the matrix: default to the platform vendor's
  own published device/OS distribution data, and say that's the basis used.
- Feature has no native-API or offline-specific behavior: a smaller matrix (current OS,
  two screen sizes, good network) is appropriate — don't pad the matrix with low-value
  combinations just to look thorough.
