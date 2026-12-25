import os, sqlite3, html
from contextlib import closing
from fastapi import FastAPI, Header, HTTPException, UploadFile, Depends
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import markdown, nh3

DB = os.getenv("DB_PATH", "docs.db")
os.makedirs(os.path.dirname(os.path.abspath(DB)), exist_ok=True)
USERS = ["alice", "bob", "carol"]  # seeded accounts, mocked auth
TAGS = {"p", "br", "div", "b", "strong", "i", "em", "u", "h1", "h2", "h3", "ul", "ol", "li"}
MAX_UPLOAD = 1_000_000
app = FastAPI()

def db(sql, *args):
    with closing(sqlite3.connect(DB)) as c, c:
        c.row_factory = sqlite3.Row
        cur = c.execute(sql, args)
        if cur.description is not None:
            return [dict(r) for r in cur.fetchall()]
        return cur.lastrowid

db("CREATE TABLE IF NOT EXISTS docs(id INTEGER PRIMARY KEY, owner TEXT, title TEXT, content TEXT)")
db("CREATE TABLE IF NOT EXISTS shares(doc_id INTEGER, user TEXT, UNIQUE(doc_id, user))")

def user(x_user: str = Header("")):
    if x_user not in USERS:
        raise HTTPException(401, "Unknown user")
    return x_user

def clean(s):
    return nh3.clean(s, tags=TAGS, attributes={})

def get_doc(doc_id, me):
    rows = db(
        "SELECT * FROM docs WHERE id=? AND (owner=? OR id IN "
        "(SELECT doc_id FROM shares WHERE user=?))",
        doc_id, me, me,
    )
    if not rows:
        raise HTTPException(404, "Document not found")
    return rows[0]

def create(me, title, content):
    return get_doc(db("INSERT INTO docs(owner,title,content) VALUES(?,?,?)", me, title, content), me)

class Doc(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field("", max_length=2_000_000)

class Share(BaseModel):
    user: str

@app.get("/")
def index():
    return FileResponse(os.path.join(os.path.dirname(__file__), "static/index.html"))

@app.get("/api/docs")
def list_docs(me=Depends(user)):
    r = db("SELECT id,title,owner FROM docs WHERE owner=? OR id IN (SELECT doc_id FROM shares WHERE user=?) ORDER BY id DESC", me, me)
    return r if isinstance(r, list) else []

@app.post("/api/docs")
def new_doc(d: Doc, me=Depends(user)):
    return create(me, d.title, clean(d.content))

@app.get("/api/docs/{doc_id}")
def read_doc(doc_id: int, me=Depends(user)):
    return get_doc(doc_id, me)

@app.put("/api/docs/{doc_id}")
def save_doc(doc_id: int, d: Doc, me=Depends(user)):
    get_doc(doc_id, me)
    db("UPDATE docs SET title=?, content=? WHERE id=?", d.title, clean(d.content), doc_id)
    return get_doc(doc_id, me)

@app.post("/api/docs/{doc_id}/share")
def share(doc_id: int, s: Share, me=Depends(user)):
    if get_doc(doc_id, me)["owner"] != me:
        raise HTTPException(403, "Only the owner can share")
    if s.user not in USERS or s.user == me:
        raise HTTPException(400, "Choose another existing user")
    db("INSERT OR IGNORE INTO shares VALUES(?,?)", doc_id, s.user)
    return {"ok": True}

@app.post("/api/upload")
def upload(file: UploadFile, me=Depends(user)):
    name, ext = os.path.splitext(file.filename or "")
    if ext.lower() not in (".txt", ".md"):
        raise HTTPException(400, "Only .txt and .md files are supported")
    raw = file.file.read(MAX_UPLOAD + 1)
    if len(raw) > MAX_UPLOAD:
        raise HTTPException(400, "File is larger than 1 MB")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(400, "File must be UTF-8 text")
    body = markdown.markdown(text) if ext.lower() == ".md" else "".join(f"<p>{html.escape(l) or '<br>'}</p>" for l in text.splitlines())
    return create(me, name[:200] or "Untitled", clean(body))
