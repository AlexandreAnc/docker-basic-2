from fastapi import FastAPI
from pydantic import BaseModel
import uuid, os, sqlite3, psycopg
from contextlib import closing
from pathlib import Path

DB_URL = os.getenv("TODO_DB_URL")
USE_POSTGRES = bool(DB_URL)

if not USE_POSTGRES:
    DB_PATH = Path(os.getenv("TODO_DB_PATH", "data/todo.db"))
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

def init_pg():
    with psycopg.connect(DB_URL, autocommit=True) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS todos (id TEXT PRIMARY KEY, title TEXT, done BOOLEAN)")

def add_pg(title):
    todo_id = str(uuid.uuid4())
    with psycopg.connect(DB_URL, autocommit=True) as conn:
        conn.execute("INSERT INTO todos (id, title, done) VALUES (%s, %s, %s)", (todo_id, title, False))
    return todo_id

def all_pg():
    with psycopg.connect(DB_URL, autocommit=True) as conn:
        rows = conn.execute("SELECT id, title, done FROM todos").fetchall()
        return {r[0]: {"title": r[1], "done": r[2]} for r in rows}

def mark_pg(todo_id):
    with psycopg.connect(DB_URL, autocommit=True) as conn:
        conn.execute("UPDATE todos SET done = TRUE WHERE id = %s", (todo_id,))

app = FastAPI(title="Todo API")
class TodoIn(BaseModel): title: str

@app.get("/health")
def health(): return {"status": "ok"}

@app.get("/todos")
def list_todos():
    if USE_POSTGRES: return all_pg()
    else: return {}

@app.post("/todos")
def create(todo: TodoIn):
    todo_id = add_pg(todo.title) if USE_POSTGRES else None
    return {"id": todo_id, "title": todo.title, "done": False}

@app.post("/todos/{todo_id}/done")
def done(todo_id: str):
    if USE_POSTGRES: mark_pg(todo_id)
    return {"id": todo_id, "done": True}

if USE_POSTGRES: init_pg()
