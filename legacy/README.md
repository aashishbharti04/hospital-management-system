# Legacy (archived)

These are the **original** command-line scripts, kept here unchanged for
historical reference. They are **not** used by the application anymore.

| File | What it was |
|------|-------------|
| `original/SOURCE CODE.py` | The full original CLI (login + register/list/search). |
| `original/FIRST page.py` | An earlier partial version of the login screen. |
| `original/table creation.py` | A scratch script for creating tables (referenced an undefined `choice`). |

Every feature here has been preserved and improved in the modern app:

- The CLI lives on at [`cli/main.py`](../cli/main.py) — same workflow, now secure.
- The web dashboard is in [`app/`](../app).

The original code had SQL injection, hardcoded credentials, a plaintext login,
duplicated logic and a broken doctor/worker search. See [`../CHANGELOG.md`](../CHANGELOG.md)
for the full list of what changed and why.
