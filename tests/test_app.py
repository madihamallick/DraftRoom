import os, tempfile, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ["DB_PATH"] = tempfile.mktemp()

from fastapi.testclient import TestClient
from main import app

c = TestClient(app)
A, B, C = ({"X-User": u} for u in ("alice", "bob", "carol"))

def test_sharing_persistence_and_sanitizing():
    d = c.post("/api/docs", headers=A, json={"title": "Plan", "content": "<h1>Hi</h1><script>x()</script>"}).json()
    url = f"/api/docs/{d['id']}"
    assert d["content"] == "<h1>Hi</h1>"
    assert c.get(url, headers=B).status_code == 404
    assert c.post(url + "/share", headers=A, json={"user": "bob"}).status_code == 200
    assert c.get(url, headers=B).json()["title"] == "Plan"
    assert c.post(url + "/share", headers=B, json={"user": "carol"}).status_code == 403
    assert c.get(url, headers=C).status_code == 404

def test_upload():
    r = c.post("/api/upload", headers=A, files={"file": ("n.md", b"# Title\n\n- one")})
    assert "<li>one</li>" in r.json()["content"]
    assert c.post("/api/upload", headers=A, files={"file": ("x.pdf", b"x")}).status_code == 400

def test_edit_persistence_and_auth():
    d = c.post(
        "/api/docs",
        headers=A,
        json={"title": "Draft", "content": "<p>First</p>"},
    ).json()
    url = f"/api/docs/{d['id']}"

    updated = c.put(
        url,
        headers=A,
        json={"title": "Renamed", "content": "<p>Updated</p>"},
    )
    assert updated.status_code == 200
    assert updated.json()["title"] == "Renamed"
    assert c.get(url, headers=A).json()["content"] == "<p>Updated</p>"
    assert c.get(url).status_code == 401
    assert c.get(url, headers=B).status_code == 404

def test_upload_size_limit():
    r = c.post(
        "/api/upload",
        headers=A,
        files={"file": ("large.txt", b"x" * 1_000_001)},
    )
    assert r.status_code == 400

def test_missing_document_and_invalid_inputs():
    assert c.get("/api/docs/999999", headers=A).status_code == 404

    empty_title = c.post(
        "/api/docs",
        headers=A,
        json={"title": "", "content": ""},
    )
    assert empty_title.status_code == 422

    d = c.post(
        "/api/docs",
        headers=A,
        json={"title": "Private", "content": ""},
    ).json()
    result = c.post(
        f"/api/docs/{d['id']}/share",
        headers=A,
        json={"user": "unknown"},
    )
    assert result.status_code == 400
