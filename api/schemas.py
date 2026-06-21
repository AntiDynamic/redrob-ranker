from __future__ import annotations

from pydantic import BaseModel, Field


class CandidatePayload(BaseModel):
    candidates: list[dict] = Field(default_factory=list)
    top_n: int = 50


class ComparePayload(BaseModel):
    candidates: list[dict] = Field(default_factory=list)
    a: str
    b: str


class EvaluationPayload(BaseModel):
    ranked_ids: list[str]
    labels: dict[str, float] | None = None
    k: int = 50
