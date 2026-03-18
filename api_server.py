#!/usr/bin/env python3
"""api_server.py — Persists Math Quest game progress using SQLite."""
import sqlite3
import json
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DB_PATH = "/home/user/workspace/math-quest/progress.db"

def get_db():
    db = sqlite3.connect(DB_PATH, check_same_thread=False)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            visitor_id TEXT PRIMARY KEY,
            stars TEXT DEFAULT '{}',
            fail_counts TEXT DEFAULT '{}',
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # Migrate: add fail_counts column if it doesn't exist
    try:
        db.execute("ALTER TABLE progress ADD COLUMN fail_counts TEXT DEFAULT '{}'")
    except sqlite3.OperationalError:
        pass  # Column already exists
    db.commit()
    return db

db = get_db()

@asynccontextmanager
async def lifespan(app):
    yield
    db.close()

app = FastAPI(lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


def get_visitor_id(request: Request) -> str:
    """Get visitor ID from proxy header, fallback to query param."""
    vid = request.headers.get("X-Visitor-Id", "")
    if not vid:
        vid = request.query_params.get("vid", "default")
    return vid


class ProgressData(BaseModel):
    stars: dict  # e.g. {"0-0": true, "0-1": true, "1-0": true}
    fail_counts: dict = {}  # e.g. {"0-0": 2, "1-1": 1}


@app.get("/api/progress")
def load_progress(request: Request):
    vid = get_visitor_id(request)
    row = db.execute("SELECT stars, fail_counts FROM progress WHERE visitor_id = ?", [vid]).fetchone()
    if row:
        return {"stars": json.loads(row[0]), "fail_counts": json.loads(row[1]) if row[1] else {}}
    return {"stars": {}, "fail_counts": {}}


@app.post("/api/progress")
def save_progress(data: ProgressData, request: Request):
    vid = get_visitor_id(request)
    stars_json = json.dumps(data.stars)
    fail_counts_json = json.dumps(data.fail_counts)
    db.execute(
        """INSERT INTO progress (visitor_id, stars, fail_counts, updated_at)
           VALUES (?, ?, ?, CURRENT_TIMESTAMP)
           ON CONFLICT(visitor_id) DO UPDATE SET
             stars = excluded.stars,
             fail_counts = excluded.fail_counts,
             updated_at = CURRENT_TIMESTAMP""",
        [vid, stars_json, fail_counts_json]
    )
    db.commit()
    return {"saved": True, "stars": data.stars, "fail_counts": data.fail_counts}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
