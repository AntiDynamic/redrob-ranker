from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class CandidateRecord:
    candidate_id: str
    name: str | None = None
    raw_text: str = ""
    skills: tuple[str, ...] = ()
    work_history: tuple[dict[str, Any], ...] = ()
    projects: tuple[dict[str, Any], ...] = ()
    education: tuple[dict[str, Any], ...] = ()
    location: str | None = None
    availability: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    raw_record: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class DataQualityReport:
    source_path: str
    detected_format: str
    total_records: int
    duplicate_candidate_ids: tuple[str, ...]
    missing_candidate_ids: int
    mapped_fields: dict[str, tuple[str, ...]]
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class RoleRequirementMatrix:
    must_have_skills: tuple[str, ...]
    strong_signal_skills: tuple[str, ...]
    good_to_have_skills: tuple[str, ...]
    seniority_expectations: tuple[str, ...]
    domain_expectations: tuple[str, ...]
    production_expectations: tuple[str, ...]
    leadership_expectations: tuple[str, ...]
    location_requirements: tuple[str, ...]
    availability_requirements: tuple[str, ...]
    risk_blockers: tuple[str, ...]
    raw_text: str


@dataclass(frozen=True)
class EvidenceItem:
    evidence_type: str
    normalized_concept: str
    source_field: str
    raw_text_snippet: str
    strength: float
    confidence: float
    polarity: str
    claim_or_proof: str
    score_impact: float


@dataclass(frozen=True)
class RiskSignal:
    risk_type: str
    severity: str
    evidence: str
    score_impact: float
    explanation: str


@dataclass(frozen=True)
class EvidenceLedger:
    candidate_id: str
    rank: int
    final_score: float
    fit_score: float
    proof_score: float
    confidence_score: float
    hireability_score: float
    risk_score: float
    positive_evidence: tuple[str, ...]
    negative_evidence: tuple[str, ...]
    missing_evidence: tuple[str, ...]
    risks: tuple[str, ...]
    interview_focus: tuple[str, ...]
    explanation: str
    ranking_uses_role_relevant_evidence_only: bool = True
