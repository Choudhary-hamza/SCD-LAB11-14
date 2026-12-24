# Rules for AI assistants

- Add a channel in a new file; do not edit `notifications.py`. Check: `git diff --stat`.
- Use only the standard library in the modules. Check: imports.
- Every public function documents what it raises. Update the README API table with it.
- Run `python -m pytest` before finishing; all tests must pass.
- No comment that only repeats the next line of code.
