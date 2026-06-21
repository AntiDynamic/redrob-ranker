from __future__ import annotations

from .evidence_ledger import build_evidence_ledger, component_scores
from .models import ScoredCandidate


def compare_scored(a: ScoredCandidate, b: ScoredCandidate) -> dict:
    scores_a = component_scores(a)
    scores_b = component_scores(b)
    stronger_b = [key for key in ("fit_score", "proof_score", "confidence_score", "hireability_score", "risk_score") if scores_b[key] > scores_a[key]]
    leader, follower = (a, b) if a.score >= b.score else (b, a)
    delta = abs(a.score - b.score)
    ledger_a = build_evidence_ledger(a)
    ledger_b = build_evidence_ledger(b)
    return {
        "winner": leader.candidate_id,
        "loser": follower.candidate_id,
        "score_delta": round(delta, 4),
        "why_a_ranks_above_b": f"{a.candidate_id} has a {a.score:.2f} score versus {b.score:.2f}; the largest differences are visible in component scores.",
        "where_b_is_stronger": stronger_b,
        "candidate_a_scores": scores_a,
        "candidate_b_scores": scores_b,
        "candidate_a_best_evidence": ledger_a.positive_evidence[:5],
        "candidate_b_best_evidence": ledger_b.positive_evidence[:5],
        "uncertainty": tuple(sorted(set(ledger_a.missing_evidence + ledger_b.missing_evidence))),
        "recruiter_should_verify": tuple(sorted(set(ledger_a.interview_focus + ledger_b.interview_focus))),
    }
