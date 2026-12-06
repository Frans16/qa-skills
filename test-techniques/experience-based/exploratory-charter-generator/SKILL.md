---
name: exploratory-charter-generator
description: >
  Applies the ISTQB experience-based technique of exploratory testing: generates
  session-based charters (mission, scope, time-box, areas to probe) for a feature or area that
  has no fixed script, or shouldn't be limited to one. Use when the user asks for "exploratory
  testing", "session-based testing", "write a testing charter", wants to find bugs in an area
  with no fixed script, or asks how to test something hard to pin down with a scenario table
  (a redesigned UI, a flaky integration, "just go poke at it and see what breaks").
---

# Exploratory Charter Generator

Scripted test cases verify what's already specified. Exploratory testing finds what wasn't —
the bug nobody wrote a case for because nobody thought of it. A charter is the only structure
that should constrain that: a clear mission so the session stays focused, a time-box so it
stays bounded, and open scope so the tester's judgment during the session actually matters.

## Inputs this skill expects

- The feature or area to explore
- Known risk signals, if any (recent changes, prior bug clusters, an integration point)
- Session length available (defaults to 60-90 minutes if not given — shorter sessions tend
  to only skim, longer ones lose focus)

## Process

1. Write the mission as a single sentence starting with "Explore <area> to discover
   <information>" — a charter without a clear discovery goal degrades into aimless clicking.
2. List 3-5 concrete starting points (not a script — entry points: "start from an empty cart",
   "start mid-checkout with an expired session"). The tester chooses the path from there.
3. Name what's explicitly out of scope for this session, so the tester doesn't drift into
   unrelated areas and burn the time-box.
4. Suggest testing heuristics relevant to the area (see `references/heuristics.md` for the
   fuller list — things like boundary conditions, state transitions, or "what would an
   impatient user do").
5. Define what to capture during the session: bugs found, questions raised, charters spawned
   for follow-up (exploratory sessions routinely surface new areas worth their own charter —
   note them rather than chasing them mid-session).

## Output format

```markdown
# Charter: <short title>

**Mission:** Explore <area> to discover <information/risk>.
**Time-box:** <duration>
**Tester:** <assign or leave blank>

## Starting points
- ...

## Out of scope
- ...

## Heuristics to apply
- ...

## Session notes (fill in during/after)
- Bugs found:
- Questions raised:
- Follow-up charters needed:
```

## Edge cases

- Area is too broad ("explore the whole app"): split into multiple charters by feature area
  rather than writing one unfocused charter — an unfocused mission produces an unfocused
  session.
- No specific risk signal given: default heuristics (boundaries, state, error handling) still
  apply; don't block on needing a reason to explore an area.
