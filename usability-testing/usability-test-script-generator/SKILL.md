---
name: usability-test-script-generator
description: >
  Generates a moderated usability test script (tasks, scenario framing, pre/post questions)
  from a user flow or prototype, designed to reveal where real users get confused rather than
  whether the feature technically works. Use whenever the user is preparing a usability test
  session, asks "write a usability test script for this flow", has a new UI/flow and wants to
  validate it with real users before launch, or needs structured tasks for a moderated or
  unmoderated test.
---

# Usability Test Script Generator

Functional testing confirms a flow works; usability testing finds out whether a real user,
with no prior knowledge of how it was built, can actually get through it without help. The
script's quality depends entirely on not leading the participant — a task that spells out the
exact button to click teaches nothing about whether that button was findable in the first
place.

## Process

1. Derive tasks from the user's real goals, not the feature's implementation. Frame each task
   as a goal ("find out how much shipping will cost for this order") not a procedure ("click
   the shipping tab") — the procedure framing defeats the entire point of the test.
2. Order tasks to follow a realistic journey, starting from where a real user would actually
   begin (often not the screen the team assumes, e.g. a search result or a shared link rather
   than the homepage).
3. Write a short pre-session framing script that sets expectations (think aloud, there are no
   wrong answers, we're testing the design not you) — participants behave very differently
   depending on whether they feel safe admitting confusion.
4. Include a small number of post-task questions per task (ease rating, what they expected to
   happen vs. what did) rather than one long survey at the very end, since specific-moment
   feedback is more reliable than end-of-session recall.
5. Note what the moderator should watch for during each task (hesitation, wrong clicks,
   verbalized confusion) so observations are captured systematically, not just the end
   success/fail outcome.

## Output format

```markdown
## Usability test script: <flow/feature>

### Intro script
<participant framing — think-aloud instructions, consent, no wrong answers>

### Task 1: <goal-framed task>
**Scenario context:** <the realistic situation the participant is placed in>
**Starting point:** <where they begin>
**Success looks like:** <for the moderator's own tracking, not read aloud>
**Watch for:** <specific hesitation points to note>
**Post-task question:** "How easy or difficult was that, and why?"

### Task 2: ...

### Closing questions
- ...
```

## Edge cases

- Prototype is incomplete (some paths are dead ends/not built yet): design tasks that stay
  within what's actually clickable, and note explicitly where the prototype's limits would
  constrain what can be observed.
- User wants to validate a specific design decision rather than general usability: still frame
  tasks around the user's goal, not the decision itself — a task that says "try using the new
  filter" biases the result toward using it rather than revealing whether they'd find it
  unprompted.
