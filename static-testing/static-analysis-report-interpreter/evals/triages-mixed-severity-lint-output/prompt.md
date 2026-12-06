---
tags: [qa-skills, static-testing]
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read]
---

We have a static analysis report with hundreds of findings like these, which ones do we
actually need to fix first?

ERROR: Possible SQL injection at db.py:42 (user_input concatenated directly into query string)
WARNING: Line too long (102 > 100 characters) at utils.py:10
WARNING: Line too long (105 > 100 characters) at utils.py:55
ERROR: Null pointer dereference possible at handler.py:88 (inside a branch that is unreachable
per the preceding guard clause at line 80)
WARNING: Unused variable 'temp' at helper.py:5
