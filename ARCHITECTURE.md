# Architecture

FastAPI serves a single HTML page and JSON API. SQLite stores document content
as HTML and sharing grants as `(doc_id, user)` rows. The database location is
configurable with `DB_PATH`.

Owners and shared users can read and edit documents; only owners can grant
shares. `X-User` is a seeded-user demo mechanism, not authentication. Content
is sanitized server-side before it is stored.

The editor uses the browser's deprecated `execCommand` API to keep the
time-boxed implementation small. Saves are last-write-wins. Real authentication,
conflict detection, unsharing, deletion, and `.docx` import were deprioritized.
Next steps would be real login, version checks on save, and a maintained editor
library.
