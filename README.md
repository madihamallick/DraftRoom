# Draftroom

A lightweight document editor with rich-text formatting, SQLite persistence,
`.txt`/`.md` import, and sharing between seeded demo users.

## Try the deployed app

Open <https://draftroom-xzs5.onrender.com/>. Select `alice`, `bob`, or `carol`
from the demo-user selector. Create a document, edit and save it, then share it
with another demo user to see it under **Shared with me**.

The user selector is mocked identity, not secure authentication. Do not use this
demo for sensitive information.

## Run locally

Requires Python 3.9 or later.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000>. Set `DB_PATH` to choose the SQLite database
location; the default is `docs.db` in the current directory.

To run the automated tests:

```sh
pytest
```

## Scope

The app supports creating, editing, saving, reopening, and sharing documents;
basic rich-text formatting; and `.txt`/`.md` imports up to 1 MB. It does not
include real authentication, concurrent-edit conflict handling, unsharing,
deletion, or `.docx` import. Saves use last-write-wins behavior.
