import csv
import hashlib
import json
import os
import secrets
import sqlite3
import time
import uuid
from collections import Counter
from contextlib import closing
from typing import Literal

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from .agent import investigate
from .engine import DATA, reconcile

app = FastAPI(title="FinGuard AI", version="1.0.0")
TOKEN = os.getenv("FG_REVIEW_TOKEN") or secrets.token_urlsafe(24)
SCHEMA = """
CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, digest TEXT UNIQUE, summary TEXT);
CREATE TABLE IF NOT EXISTS cases(id TEXT PRIMARY KEY, run TEXT, category TEXT,
 evidence TEXT, status TEXT DEFAULT 'open');
CREATE INDEX IF NOT EXISTS by_run ON cases(run,category);
CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY, target TEXT, actor TEXT,
 action TEXT, detail TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP);
"""


def connection():
    return sqlite3.connect(os.getenv("FG_DB", "finguard.sqlite3"), timeout=5)


def database():
    with closing(connection()) as db:
        db.executescript(SCHEMA)
        with db:
            yield db


def reviewer(authorization: str = Header("")):
    if not secrets.compare_digest(authorization.encode(), ("Bearer "+TOKEN).encode()):
        raise HTTPException(401, "Analyst token required")
    return "pilot-analyst"


@app.middleware("http")
async def observe(request: Request, call_next):
    started = time.monotonic()
    response = await call_next(request)
    trace = uuid.uuid4().hex
    response.headers.update({"X-Trace-ID": trace, "Cache-Control": "no-store",
                             "X-Frame-Options": "DENY"})
    print(json.dumps(dict(trace=trace, method=request.method, status=response.status_code,
                          elapsed_ms=round((time.monotonic()-started)*1000, 2))), flush=True)
    return response


@app.exception_handler(RequestValidationError)
async def invalid(request, exc):
    return JSONResponse({"detail": "Invalid request fields or limits"}, 422)


@app.exception_handler(sqlite3.Error)
async def unavailable(request, exc):
    return JSONResponse({"detail": "Storage unavailable"}, 503)


@app.get("/")
def home():
    return FileResponse(DATA.parent / "app/index.html")


@app.get("/health")
def health():
    return {"status": "healthy", "service": "finguard-ai", "version": "1.0.0"}


@app.get("/ready")
def ready(db=Depends(database)):
    db.execute("SELECT id FROM runs LIMIT 1")
    return {"ready": True}


class Dataset(BaseModel):
    model_config = ConfigDict(extra="forbid")
    orders: str = Field(max_length=1000000)
    settlements: str = Field(max_length=1000000)


@app.post("/runs")
def run(dataset: Dataset | None = None, db=Depends(database)):
    parts = dataset.model_dump() if dataset else {
        k: (DATA/"fixtures"/(k+".csv")).read_text() for k in ("orders", "settlements")}
    digest = hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()
    try:
        rows = list(reconcile(**parts))
    except (ValueError, csv.Error) as exc:
        raise HTTPException(422, str(exc) if isinstance(exc, ValueError) else "Invalid CSV")
    rid = digest[:24]
    summary = dict(run_id=rid, dataset_version=digest, status="complete",
                   counts=Counter(r["category"] for r in rows), total=len(rows))
    if db.execute("INSERT OR IGNORE INTO runs VALUES(?,?,?)",
                  (rid, digest, json.dumps(summary))).rowcount:
        db.executemany("INSERT INTO cases(id,run,category,evidence) VALUES(?,?,?,?)",
                       [(rid+"-"+r["invoice_id"], rid, r["category"], json.dumps(r))
                        for r in rows if r["category"] != "MATCH"])
    return summary


@app.get("/runs")
def history(db=Depends(database)):
    return [json.loads(x[0]) for x in db.execute("SELECT summary FROM runs ORDER BY rowid DESC")]


@app.get("/runs/{rid}")
def summary(rid: str, db=Depends(database)):
    row = db.execute("SELECT summary FROM runs WHERE id=?", (rid,)).fetchone()
    if not row:
        raise HTTPException(404, "Unknown run")
    return json.loads(row[0])


def unpack(row):
    return dict(**json.loads(row[1]), exception_id=row[0], status=row[2])


@app.get("/runs/{rid}/exceptions")
def queue(rid: str, category: str = "", offset: int = Query(0, ge=0),
          limit: int = Query(25, ge=1, le=100), db=Depends(database)):
    summary(rid, db)
    where = " FROM cases WHERE run=? AND (?='' OR category=?)"
    args = (rid, category, category)
    total = db.execute("SELECT count(*)"+where, args).fetchone()[0]
    rows = db.execute("SELECT id,evidence,status"+where+" ORDER BY id LIMIT ? OFFSET ?",
                      (*args, limit, offset))
    return dict(total=total, items=[unpack(r) for r in rows])


@app.get("/exceptions/{eid}")
def detail(eid: str, db=Depends(database)):
    row = db.execute("SELECT id,evidence,status FROM cases WHERE id=?", (eid,)).fetchone()
    if not row:
        raise HTTPException(404, "Unknown exception")
    return unpack(row)


@app.post("/exceptions/{eid}/investigate")
def draft(eid: str, db=Depends(database)):
    result = investigate(detail(eid, db))
    db.execute("INSERT INTO audit(target,actor,action,detail) VALUES(?,?,?,?)",
               (eid, "system", result["verdict"], json.dumps(result)))
    return result


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    decision: Literal["reviewed", "escalated"]


@app.post("/exceptions/{eid}/review")
def review(eid: str, body: Decision, actor=Depends(reviewer), db=Depends(database)):
    detail(eid, db)
    if not db.execute("UPDATE cases SET status=? WHERE id=? AND status='open'",
                      (body.decision, eid)).rowcount:
        raise HTTPException(409, "Already decided")
    db.execute("INSERT INTO audit(target,actor,action,detail) VALUES(?,?,?,?)",
               (eid, actor, body.decision, "{}"))
    return detail(eid, db)


@app.get("/exceptions/{eid}/audit")
def audit(eid: str, db=Depends(database)):
    detail(eid, db)
    return [dict(actor=a, action=b, created=c, detail=json.loads(d))
            for a,b,c,d in db.execute(
                "SELECT actor,action,created,detail FROM audit WHERE target=? ORDER BY seq", (eid,))]


if __name__ == "__main__":
    import uvicorn
    if not os.getenv("FG_REVIEW_TOKEN"):
        print("Temporary local analyst token", TOKEN, flush=True)
    uvicorn.run(app, host=os.getenv("FG_BIND","127.0.0.1"), port=8000, access_log=False)
