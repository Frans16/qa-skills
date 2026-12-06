---
name: statement-branch-coverage-analyzer
description: >
  Applies the ISTQB white-box techniques of statement and branch (decision) coverage: reads
  actual source code or a coverage report, identifies which statements and branches are
  untested, and generates the specific test inputs needed to exercise them. Use whenever the
  user pastes code or a coverage report (lcov, Istanbul, coverage.py) and wants to know what's
  untested, asks "generate tests for the branches that aren't covered yet", or wants to verify 100%
  branch coverage on a specific function before merging.
---

# Statement & Branch Coverage Analyzer

Statement coverage (every line executed at least once) is the weaker of the two — it can hit
100% while never testing the `false` side of a condition. Branch (decision) coverage requires
every decision outcome to be exercised, which is what actually catches logic errors in
conditionals. Always report both; a statement-coverage-only number overstates confidence.

## Process

1. If given a coverage report, parse it for uncovered lines/branches directly rather than
   re-deriving coverage from scratch.
2. If given raw source with no coverage report, read the control flow and identify every
   decision point (`if`, `else`, ternary, `&&`/`||` short-circuit branches, loop
   zero-iterations vs. at-least-once, `switch`/`case` including default) — note that each
   boolean sub-expression in a compound condition is its own branch for full modified
   condition/decision coverage (MC/DC), a stricter variant worth mentioning but not assuming
   is required unless the user's context calls for it (e.g. safety-critical code).
3. For each uncovered branch, derive the concrete input/state that would exercise it —
   generic coverage tools tell you *where* the gap is, not what test actually closes it; that
   derivation is this skill's value.
4. Flag unreachable code if any branch appears logically impossible to hit given the function's
   actual constraints — that's a different problem (dead code or a latent logic error) than a
   coverage gap, and shouldn't be reported as "just write a test for it."

## Output format

```markdown
## Coverage analysis: <file/function>

**Statement coverage:** 82% (14/17 lines)
**Branch coverage:** 60% (6/10 branches)

### Uncovered branches
| Location | Condition | Untested outcome | Suggested test input |
|----------|-----------|---------------------|-------------------------|
| line 42 | `if (user.role === 'admin')` | false branch | A non-admin user object |
| line 58 | `items.length > 0` loop guard | zero-iteration case | Empty `items` array |

### Possibly unreachable
| Location | Why it looks unreachable |
|----------|----------------------------|
```

## Edge cases

- Code has heavy external dependencies (DB, network) making some branches hard to reach
  without mocking: say what needs to be mocked/stubbed to reach the branch, rather than
  silently skipping it from the suggestion list.
- Report format isn't recognized: ask for the raw source instead of guessing at the tool's
  schema — a wrong parse would misreport coverage.
