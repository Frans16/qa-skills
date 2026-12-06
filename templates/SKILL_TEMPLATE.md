---
name: skill-name-in-kebab-case
description: >
  What this skill does, in one or two sentences. Then say explicitly when to trigger it —
  name concrete phrases and contexts a real user would type, not just a capability summary.
  Err on the side of a slightly "pushy" description (Claude currently undertriggers skills):
  "Make sure to use this whenever the user mentions X, Y, or Z, even if they don't name the
  skill directly."
---

# Skill Name

One short paragraph: what problem this solves and for whom (a QA engineer writing test
cases, a test lead drafting a plan, etc). Explain the *why*, not just the steps — a model
with context on why a step matters handles edge cases better than one just told to follow it.

## Inputs this skill expects

- What the user needs to provide (a user story, a Figma link, an OpenAPI spec, a log dump)
- What's optional vs required
- What to do when a required input is missing (ask, don't guess silently)

## Process

1. Step one, written as an imperative instruction.
2. Step two. Explain any non-obvious judgment call here.
3. ...

## Output format

Define the exact structure the output must follow. Example:

```markdown
## Test Case: <short title>
**Preconditions:** ...
**Steps:** ...
**Expected result:** ...
**Priority:** High / Medium / Low
```

## Examples

**Input:** a one-line description of a realistic input.
**Output:** a one-line description of what the skill produces for it.

## Edge cases

- What happens with ambiguous or incomplete input
- What happens when the requested scope is very large (ask to scope down vs. attempt all)

---

Delete this template's placeholder sections once filled in; don't leave comments explaining
what used to be here.
