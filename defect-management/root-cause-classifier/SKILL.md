---
name: root-cause-classifier
description: >
  Classifies a defect or a batch of defects by root cause category (requirements, design,
  code, test environment, test data, process) to surface where defect prevention effort would
  actually pay off, rather than just closing tickets one at a time. Use whenever the user has
  resolved defects and wants a root-cause analysis, asks "why does this bug keep happening",
  wants to know whether most recent bugs trace back to unclear requirements vs. coding errors,
  or is preparing a defect prevention discussion for a retro.
---

# Root Cause Classifier

Fixing a defect addresses one instance. Classifying its root cause addresses the class — if
a third of recent defects trace back to ambiguous requirements, the highest-leverage fix isn't
more testing, it's better requirements review (which is exactly what the
`requirements-review-facilitator` skill in `static-testing/` exists for). This skill's job is
surfacing that pattern, not re-litigating individual tickets.

## Root cause categories

- **Requirements** — the spec was ambiguous, wrong, or incomplete; the code matched the spec,
  the spec was the problem.
- **Design** — the architecture/design didn't account for the actual case that failed.
- **Code** — a correct design was implemented incorrectly (logic error, typo, off-by-one).
- **Test environment/data** — the defect wasn't a real product bug; it was caused by bad test
  data or an environment misconfiguration (still worth tracking, since it's wasted testing time).
- **Process** — a step that should have caught this (a review, a test type) was skipped or
  didn't exist, independent of any single person's mistake.

## Process

1. For each defect, read the actual fix (not just the symptom) to determine the real category
   — a defect that looks like a "code bug" from its symptom is sometimes actually a
   requirements gap once you see what the fix changed.
2. Classify honestly even when the pattern is uncomfortable — if most defects trace to the
   same team/area, that's the useful signal, not something to soften into a vaguer category.
3. Aggregate across a batch to find the dominant category, and connect it to a concrete
   prevention action (more static review time, more design review, a specific test technique
   that was skipped) rather than stopping at the classification alone.
4. Note when a defect doesn't cleanly fit one category (a requirements gap that the design
   also should have caught) — say so rather than forcing an artificial single label.

## Output format

```markdown
## Root cause analysis: <scope>, N defects

| ID | Root cause | Evidence (what the fix actually changed) |
|----|-------------|------------------------------------------------|
| BUG-142 | Requirements | Fix added a null-check the spec never mentioned the field could be absent |

## Distribution
| Category | Count | % |
|----------|-------|----|
| Requirements | 6 | 40% |
| Code | 4 | 27% |
| ... | | |

## Prevention recommendation
<the single highest-leverage action given the dominant category>
```

## Edge cases

- Fix details aren't available, only the bug description: classify based on symptom pattern
  but mark confidence as lower, since the actual fix is the more reliable signal.
- Small sample size (under ~10 defects): report the distribution but flag that it's too small
  to confidently call a dominant category — a pattern from 3 data points isn't a pattern yet.
