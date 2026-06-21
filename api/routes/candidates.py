from __future__ import annotations

from fastapi import APIRouter, HTTPException

from api.services.ranker_service import get_candidate, list_candidates

router = APIRouter()


@router.get("/candidates")
def candidates() -> list[dict]:
    return list_candidates()


@router.get("/candidates/{candidate_id}")
def candidate_detail(candidate_id: str) -> dict:
    candidate = get_candidate(candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found. Run ranking first.")
    return candidate
