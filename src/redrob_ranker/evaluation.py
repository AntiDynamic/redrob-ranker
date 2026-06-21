from __future__ import annotations

from math import log2
from typing import Mapping


def precision_at_k(ranked_ids: list[str], relevant_ids: set[str], k: int) -> float:
    if k <= 0:
        return 0.0
    return len(set(ranked_ids[:k]) & relevant_ids) / min(k, len(ranked_ids) or k)


def recall_at_k(ranked_ids: list[str], relevant_ids: set[str], k: int) -> float:
    if not relevant_ids:
        return 0.0
    return len(set(ranked_ids[:k]) & relevant_ids) / len(relevant_ids)


def ndcg_at_k(ranked_ids: list[str], labels: Mapping[str, float], k: int) -> float:
    gains = [labels.get(candidate_id, 0.0) for candidate_id in ranked_ids[:k]]
    dcg = sum((2**gain - 1) / log2(index + 2) for index, gain in enumerate(gains))
    ideal = sorted(labels.values(), reverse=True)[:k]
    idcg = sum((2**gain - 1) / log2(index + 2) for index, gain in enumerate(ideal))
    return 0.0 if idcg == 0 else dcg / idcg


def evaluate_ranked_ids(ranked_ids: list[str], labels: Mapping[str, float] | None = None, k: int = 50) -> dict:
    if not labels:
        return {
            "mode": "proxy",
            "note": "No ground-truth labels were found. Use synthetic/stress evaluation for proxy quality only.",
            "candidate_count": len(ranked_ids),
            "k": k,
        }
    relevant = {candidate_id for candidate_id, label in labels.items() if label > 0}
    return {
        "mode": "labeled",
        "precision_at_k": round(precision_at_k(ranked_ids, relevant, k), 6),
        "recall_at_k": round(recall_at_k(ranked_ids, relevant, k), 6),
        "ndcg_at_k": round(ndcg_at_k(ranked_ids, labels, k), 6),
        "k": k,
    }
