# AI workflow

AI assistance was used to draft and review implementation, tests, and submission
documentation. Claude was used for the initial code and documentation draft;
GitHub Copilot was used to help refine the implementation and tests.

I kept the project intentionally scoped to a single-page editor, SQLite
persistence, seeded demo users, and `.txt`/`.md` import. Real authentication,
concurrent-edit handling, unsharing, and `.docx` support remain out of scope.
AI suggestions are not a substitute for production security review.

I manually tested the deployed application at https://draftroom-xzs5.onrender.com/.
Automated verification: `python3 -m pytest tests/test_app.py` — 5 tests passed.

The remaining deliverables are the walkthrough video and Google Drive folder link.
