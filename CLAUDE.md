# Instructions for working in this repo

This repo is a public, personal collection of Claude Code skills for Quality Assurance,
organized by the ISTQB CTFL syllabus. Keep these constraints in mind when adding or editing
anything here:

- **No generic categories.** Every skill lives under a folder that maps to a real ISTQB
  concept (a syllabus chapter, a named technique, or a specialist module). If a new skill
  doesn't fit one of the existing folders, check whether it maps to an ISTQB concept not yet
  represented here before inventing a new catch-all folder.
- **Public repo, no internal references.** Nothing here should reference a specific company's
  internal tools, Lark/Slack workspace, private vault, or proprietary workflow. Keep examples
  generic and portable.
- **English only.** All SKILL.md content, references, scripts, and docs are written in
  English, regardless of the chat language used to request a change.
- **Run `python3 scripts/validate_skill.py` before considering any skill addition done.** It
  checks frontmatter completeness, name/folder consistency, and body length.
- **New skills need `evals/` test cases** before being considered complete, per
  `CONTRIBUTING.md` — a skill with no way to verify its output is doing what it claims isn't
  finished, it's a draft.
- **Security-adjacent skills (`security-testing/`) stay defensive.** Test case generation and
  threat modeling only — never exploit code or offensive tooling.
