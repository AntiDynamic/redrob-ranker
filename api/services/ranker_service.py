from __future__ import annotations

from dataclasses import asdict

from redrob_ranker.comparison import compare_scored
from redrob_ranker.evidence_ledger import build_evidence_ledger
from redrob_ranker.evaluation import evaluate_ranked_ids
from redrob_ranker.scoring import rank_scored_candidates, score_candidates

STATE: dict = {"scored": [], "ranked": [], "ledgers": []}


def run_ranking(candidates: list[dict], top_n: int = 50) -> dict:
    scored = score_candidates(candidates)
    ranked = rank_scored_candidates(scored, top_n=min(top_n, len(scored)))
    by_id = {row.candidate_id: row for row in scored}
    ledgers = [build_evidence_ledger(by_id[row.candidate_id], row) for row in ranked]
    STATE.update({"scored": scored, "ranked": ranked, "ledgers": ledgers})
    return {
        "metadata": {
            "project": "EvidenceGraph Ranker",
            "candidate_count": len(scored),
            "top_n": len(ranked),
            "ranking_uses_role_relevant_evidence_only": True,
        },
        "rankings": [asdict(ledger) for ledger in ledgers],
    }


def list_candidates() -> list[dict]:
    return [asdict(ledger) for ledger in STATE.get("ledgers", [])]


def get_candidate(candidate_id: str) -> dict | None:
    for ledger in STATE.get("ledgers", []):
        if ledger.candidate_id == candidate_id:
            return asdict(ledger)
    return None


def compare_candidates(candidates: list[dict], a: str, b: str) -> dict:
    scored = {row.candidate_id: row for row in score_candidates(candidates)}
    if a not in scored or b not in scored:
        raise KeyError("candidate id not found")
    return compare_scored(scored[a], scored[b])


def evaluate(ranked_ids: list[str], labels: dict[str, float] | None, k: int) -> dict:
    return evaluate_ranked_ids(ranked_ids, labels, k)
