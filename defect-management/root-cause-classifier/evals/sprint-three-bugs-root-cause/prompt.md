---
tags: [qa-skills, defect-management]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

We just fixed 3 bugs this sprint: BUG-301 fix added a null-check for a field the spec never
mentioned could be empty. BUG-302 fix corrected a typo in a date-format string in the code.
BUG-303 fix was adding a missing code review step after we realized nobody looked at the PR
that introduced a bad migration. Classify root causes and tell us where to focus prevention
effort.
