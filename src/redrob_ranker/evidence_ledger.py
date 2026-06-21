from __future__ import annotations

from .evidence_graph import build_evidence_graph
from .models import RankedCandidate, ScoredCandidate
from .risk import detect_risks
from .schema import EvidenceLedger


def component_scores(scored: ScoredCandidate) -> dict[str, float]:
    total_positive = max(scored.score + scored.components.risk, 1.0)
    fit = scored.components.role + scored.components.skills + scored.components.retrieval + scored.components.ranking
    proof = scored.components.production + scored.components.engineering + scored.components.product + scored.components.profile_evidence
    confidence = scored.components.confidence
    hireability = scored.components.availability + scored.components.logistics
    return {
        "final_score": round(max(0.0, min(100.0, scored.score)), 4),
        "fit_score": round(max(0.0, min(100.0, fit / total_positive * 100)), 4),
        "proof_score": round(max(0.0, min(100.0, proof / total_positive * 100)), 4),
        "confidence_score": round(max(0.0, min(100.0, confidence * 10)), 4),
        "hireability_score": round(max(0.0, min(100.0, hireability / max(total_positive, 1.0) * 100)), 4),
        "risk_score": round(max(0.0, min(100.0, 100.0 - scored.components.risk * 5)), 4),
    }


def build_evidence_ledger(scored: ScoredCandidate, ranked: RankedCandidate | None = None) -> EvidenceLedger:
    graph = build_evidence_graph(scored)
    risks = detect_risks(scored)
    positive = tuple(item.raw_text_snippet for item in graph if item.polarity == "positive")[:8]
    negative = tuple(item.raw_text_snippet for item in graph if item.polarity == "negative")[:8]
    missing = []
    if scored.features.retrieval_quality_score <= 0:
        missing.append("retrieval/search proof")
    if scored.features.production_score <= 0:
        missing.append("production shipping proof")
    if scored.features.leadership_score <= 0:
        missing.append("leadership or ownership evidence")
    interview = tuple(f"Verify {item}" for item in (missing or ["depth of claimed strongest evidence"]))[:4]
    scores = component_scores(scored)
    explanation = ranked.reasoning if ranked else "Candidate scored from role-relevant evidence extracted from the supplied record."
    return EvidenceLedger(
        candidate_id=scored.candidate_id,
        rank=ranked.rank if ranked else 0,
        final_score=scores["final_score"],
        fit_score=scores["fit_score"],
        proof_score=scores["proof_score"],
        confidence_score=scores["confidence_score"],
        hireability_score=scores["hireability_score"],
        risk_score=scores["risk_score"],
        positive_evidence=positive,
        negative_evidence=negative,
        missing_evidence=tuple(missing),
        risks=tuple(risk.explanation for risk in risks),
        interview_focus=interview,
        explanation=explanation,
    )
