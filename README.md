# Draftroom

A lightweight document editor with SQLite persistence, basic rich-text formatting,
`.txt` and `.md` import, and sharing between seeded demo users.

## Run locally

Requires Python 3.9 or later.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000>. The app creates `docs.db` in the current
directory. Set `DB_PATH` to use a different SQLite file.

## Demo flow

Choose `alice`, `bob`, or `carol` in the user selector. Create a document,
edit and save it, then use **Share** to grant another demo user access.
The sidebar separates owned and shared documents. The user selector is mocked
identity, not secure authentication.

## Supported functionality

- Create, rename, edit, save, and reopen documents.
- Basic bold, italic, underline, headings, and lists.
- Import `.txt` and `.md` files up to 1 MB.
- Server-side HTML sanitization and SQLite persistence.

Run automated tests with `pytest`.

## Scope and limitations

This demo does not provide real authentication, concurrent-edit conflict
handling, unsharing, deletion, or `.docx` import. Shared users can edit
documents, and simultaneous saves use last-write-wins behavior. Do not use
this demo for sensitive documents.
