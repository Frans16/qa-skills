# Exploratory testing heuristics

A grab-bag of lenses to suggest in a charter's "Heuristics to apply" section. Pick 2-4 that
fit the area being tested — listing all of them in every charter dilutes focus.

- **Boundaries** — smallest, largest, zero, one-more-than-max for every bounded input or list.
- **State transitions** — pause/resume, back button, refresh, logout-mid-action; does the app
  recover to a sane state or get stuck?
- **CRUD completeness** — for any entity, can you create, read, update, and delete it, and
  does deleting it clean up everything that referenced it?
- **Interruption** — what happens if the user's network drops, their session expires, or they
  switch tabs/apps mid-action?
- **Configuration variation** — different roles, different account states (new vs. long-time
  user, free vs. paid), different locales.
- **The impatient user** — double-clicks, mashes back/forward, submits the same form twice.
- **The confused user** — enters data in the wrong field, ignores instructions, uses the
  browser's native controls instead of the app's.
- **Claims vs. reality** — does the UI's stated behavior (a tooltip, a label, an error message)
  match what the system actually does?
- **Data sensitivity** — does anything in this area touch PII, payment info, or credentials?
  If so, probe what's exposed in logs, URLs, or error messages.
