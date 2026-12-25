# AI workflow

AI assistance was used to draft and review implementation, tests, and submission
documentation. Claude was used for the initial code and documentation draft;
GitHub Copilot was used to help refine the implementation and tests.

I kept the project intentionally scoped to a single-page editor, SQLite
persistence, seeded demo users, and `.txt`/`.md` import. Real authentication,
concurrent-edit handling, unsharing, and `.docx` support remain out of scope.
AI suggestions are not a substitute for production security review.

Verification: run `pytest` and manually check create, edit, save/reopen, import,
sharing, and access denial for an unshared user before submission. Record any
failures or changes made during that verification here; do not claim checks
passed unless you ran them.
