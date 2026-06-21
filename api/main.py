from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from .routes import candidates, compare, evaluation, exports, ranking

app = FastAPI(title="EvidenceGraph Ranker API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ranking.router, prefix="/api")
app.include_router(candidates.router, prefix="/api")
app.include_router(compare.router, prefix="/api")
app.include_router(evaluation.router, prefix="/api")
app.include_router(exports.router, prefix="/api")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "project": "EvidenceGraph Ranker"}


@app.get("/api/demo-data")
def demo_data() -> dict:
    return {"message": "Run python demo.py to generate outputs/ranked_candidates.json for the console."}
