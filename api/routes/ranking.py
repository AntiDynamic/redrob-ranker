from __future__ import annotations

from fastapi import APIRouter, HTTPException

from api.schemas import CandidatePayload
from api.services.ranker_service import run_ranking

router = APIRouter()


@router.post("/rank")
def rank(payload: CandidatePayload) -> dict:
    if not payload.candidates:
        raise HTTPException(status_code=400, detail="No candidates supplied")
    return run_ranking(payload.candidates, payload.top_n)
