---
name: static-analysis-report-interpreter
description: >
  Turns raw static analysis tool output (linter, SAST scanner, type checker, complexity
  analyzer) into a prioritized, actionable list that separates real defects from style noise.
  Use whenever the user pastes lint/SAST output and asks what to actually fix, has a static
  analysis report with hundreds of findings and needs it triaged, or asks "which of these
  warnings actually matter". This is about interpreting tool output as a static-testing
  activity, not running the scan or fixing the code (use code-review for that).
---

# Static Analysis Report Interpreter

Static analysis tools are tuned to flag everything plausible, which means most of what they
emit is noise relative to any given team's priorities. A 400-finding report that gets handed
to a developer unfiltered gets ignored wholesale. This skill's job is triage: which findings
are real defects with real impact, which are style preferences, and which are false positives
for this specific codebase's context.

## Process

1. Group findings by category (security, correctness/bug-risk, maintainability, style) —
   these need different handling, not one flat severity scale.
2. For security and correctness findings, assess actual reachability/impact where the code
   context allows it — a theoretical null-deref in genuinely unreachable code is not the same
   priority as one on a hot path handling user input.
3. For style/convention findings, batch them as one line item ("47 formatting findings,
   auto-fixable with `<formatter>`") rather than listing all 47 individually — a report that
   reads as 47 separate action items for whitespace wastes the reader's attention.
4. Flag likely false positives explicitly, with the reason, rather than silently dropping them
   — a tool emitting the same false positive repeatedly is worth suppressing at the config
   level, which the user can only do if told which finding and why.
5. Order the final list by actual risk, not by the tool's own severity label — tools routinely
   mislabel severity for their own heuristic reasons.

## Output format

```markdown
## Static analysis triage: <N total findings>

### Fix now (real defects, real impact)
| Location | Issue | Why it matters |
|----------|-------|------------------|

### Fix when convenient (real but low impact)
| Location | Issue |
|----------|-------|

### Likely false positive (verify before suppressing)
| Location | Issue | Why likely false |
|----------|-------|---------------------|

### Style/convention (batch, auto-fixable)
<count + the one command/config change that resolves the batch>
```

## Edge cases

- Report mixes multiple tools with overlapping findings on the same line: deduplicate by
  underlying issue, not by raw finding count, so the same null-check gap reported by two tools
  doesn't look like two separate problems.
- No code context available, only the raw tool output: triage by category and the tool's own
  rule documentation, and say explicitly that reachability/impact couldn't be verified without
  seeing the code.
