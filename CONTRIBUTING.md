# Contributing

## Adding a new skill

1. Pick the ISTQB-aligned folder it belongs in (`fundamentals/`, `static-testing/`,
   `test-techniques/<black-box|white-box|experience-based>/`, `test-management/`,
   `test-tools/`, `defect-management/`, or one of the specialist modules: `test-automation/`,
   `agile-testing/`, `performance-testing/`, `security-testing/`, `usability-testing/`,
   `mobile-testing/`, `ai-based-testing/`). Don't invent a new generic category — if a skill
   doesn't map to a real ISTQB concept or technique, that's a sign it needs to be scoped more
   specifically, not that it needs a new catch-all folder.
2. Copy `templates/SKILL_TEMPLATE.md` into `<domain>/<skill-name>/SKILL.md`.
3. Write the description first. It is the only thing Claude sees before deciding whether to
   consult the skill at all, so be specific about *when* to trigger it, not just what it
   does. Include concrete trigger phrases and contexts. A description like "generates test
   cases" undertriggers; "generates a test case table from a user story, PRD, or Figma flow —
   use whenever the user asks for test cases, test scenarios, QA coverage, or to validate an
   existing scenario table" triggers correctly.
4. Keep `SKILL.md` itself under ~500 lines. If you're pushing past that, move detail into
   `references/<topic>.md` and point to it from the body instead of inlining everything.
5. Put deterministic, repeated work in `scripts/`, not in prose instructions. If three
   different runs of a skill would all write the same helper script from scratch, that
   script belongs in `scripts/` instead.
6. Add 2-3 realistic test prompts under `evals/` (see the skill-creator skill for the exact
   format) if the skill's output is objectively checkable (a file format, a fixed template, a
   required field set). Skip evals for genuinely subjective output.
7. Run `python scripts/validate_skill.py <path-to-skill>` before opening a PR.
8. Add the skill to the table in `README.md` and to `.claude-plugin/marketplace.json`.

## Principle of no surprise

A skill must not contain anything that could compromise a user's system or mislead them
about what it does. Describe exactly what the skill produces and how — no skill should
silently exfiltrate data, fabricate test results, or claim a test passed without running it.

## Writing style

- Imperative instructions ("Generate the test case table", not "You should generate...").
- Explain *why* a rule matters instead of writing bare MUSTs — a model with context on why
  something matters applies it better to edge cases than one just told to follow a rule.
- Don't over-fit to one example input. A skill tuned to pass on three specific test prompts
  but fragile on everything else isn't done — generalize instead of special-casing.

## Review checklist for PRs

- [ ] `SKILL.md` has valid frontmatter (`name`, `description`; both required)
- [ ] Description names concrete trigger phrases/contexts, not just a capability summary
- [ ] No hardcoded secrets, tokens, or user-specific paths in scripts or references
- [ ] `scripts/validate_skill.py` passes
- [ ] README table and marketplace manifest both updated
