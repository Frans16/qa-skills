---
name: defect-triage-assistant
description: >
  Triages a batch of open defects into severity and priority using ISTQB's distinction
  between the two (severity = impact if it occurs, priority = urgency of fixing), and flags
  duplicates and stale items. Use whenever the user has a backlog of open bugs to triage before
  a planning meeting, asks "rank these bugs by what matters most", a bug tracker export
  needs cleaning up before sprint planning, or severity/priority labels on existing tickets
  look inconsistent and need a pass.
---

# Defect Triage Assistant

Severity and priority get conflated constantly, and that conflation is where triage goes
wrong: a cosmetic bug (low severity) right before a demo can be high priority, while a severe
bug in a rarely-used admin tool might sit at low priority for a while. Keep the two axes
separate through the whole process, don't let one quietly stand in for the other.

## The distinction

- **Severity** — how bad is the impact if this defect occurs, independent of context (data
  loss > broken core flow > degraded-but-workable > cosmetic).
- **Priority** — how urgently should this be fixed, given business context right now
  (release timing, how many users hit it, whether a workaround exists, contractual/compliance
  deadlines).

## Process

1. For each defect, assess severity on its technical impact alone, not on current business
   pressure — this stays stable even if priority shifts.
2. Assess priority separately, factoring in: how many users/how often it's hit, whether a
   workaround exists, proximity to a release or demo, and any compliance/contractual deadline.
3. Flag likely duplicates: defects describing the same underlying symptom with different
   wording, or reported against different surfaces of the same root cause — don't merge them
   outright, surface the suspected duplicate pairing for a human to confirm.
4. Flag stale items: defects open far longer than the team's usual resolution time with no
   recent activity, which usually means either it's been deprioritized by default (should be
   explicit) or it's been forgotten (should be revisited).
5. Flag inconsistent existing labels: a defect marked Low severity but described in a way that
   sounds Critical (or vice versa) — this is a sign the original labeling needs a second look,
   not something to silently relabel without flagging why.

## Output format

```markdown
## Triage: <scope>, N defects

| ID | Severity | Priority | Rationale | Flag |
|----|----------|----------|-------------|------|
| BUG-142 | Critical | High | Data loss on concurrent edit, hit by ~5% of active users | |
| BUG-156 | Low | Low | Typo in rarely-seen tooltip | Possible duplicate of BUG-140 |

## Suspected duplicates
- BUG-156 / BUG-140 — both describe the same tooltip text, confirm before merging

## Stale (no activity > 30 days, open)
- BUG-98 — opened 3 months ago, no comments since triage
```

## Edge cases

- Severity/priority were already set inconsistently project-wide, not just for a few tickets:
  note the systemic pattern explicitly ("defects reported by the support team skew toward
  overstated severity") rather than only flagging individual tickets.
- No information to assess business priority (release timing, usage data unavailable): assess
  severity confidently, and say explicitly that priority can't be set without that input
  rather than guessing at business context.
