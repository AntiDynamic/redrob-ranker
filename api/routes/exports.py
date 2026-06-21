from __future__ import annotations

import csv
import io

from fastapi import APIRouter
from fastapi.responses import JSONResponse, PlainTextResponse

from api.services.ranker_service import list_candidates

router = APIRouter()


@router.get("/exports/ranked-json")
def ranked_json() -> JSONResponse:
    return JSONResponse({"rankings": list_candidates()})


@router.get("/exports/ranked-csv")
def ranked_csv() -> PlainTextResponse:
    rows = list_candidates()
    handle = io.StringIO()
    writer = csv.DictWriter(handle, fieldnames=["rank", "candidate_id", "final_score", "fit_score", "proof_score", "confidence_score", "hireability_score", "risk_score", "explanation"])
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row.get(key, "") for key in writer.fieldnames})
    return PlainTextResponse(handle.getvalue(), media_type="text/csv")
