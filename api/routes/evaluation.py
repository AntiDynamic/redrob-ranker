from __future__ import annotations

from fastapi import APIRouter

from api.schemas import EvaluationPayload
from api.services.ranker_service import evaluate

router = APIRouter()


@router.post("/evaluate")
def run_evaluation(payload: EvaluationPayload) -> dict:
    return evaluate(payload.ranked_ids, payload.labels, payload.k)
