from __future__ import annotations

from fastapi import APIRouter, HTTPException

from api.schemas import ComparePayload
from api.services.ranker_service import compare_candidates

router = APIRouter()


@router.post("/compare")
def compare(payload: ComparePayload) -> dict:
    try:
        return compare_candidates(payload.candidates, payload.a, payload.b)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
