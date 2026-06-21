from __future__ import annotations

import gzip
import json

from redrob_ranker.battlecards import battle_card
from redrob_ranker.comparison import compare_scored
from redrob_ranker.evaluation import evaluate_ranked_ids, ndcg_at_k, precision_at_k, recall_at_k
from redrob_ranker.evidence_graph import build_evidence_graph
from redrob_ranker.evidence_ledger import build_evidence_ledger
from redrob_ranker.fairness import role_relevant_record
from redrob_ranker.io import detect_file_type, iter_candidates, load_normalized_candidates, normalize_candidate
from redrob_ranker.job_understanding import parse_job_description
from redrob_ranker.negation import is_negated
from redrob_ranker.normalization import normalize_concept
from redrob_ranker.risk import detect_risks
from redrob_ranker.scoring import rank_scored_candidates, score_candidate
from tests.fixtures import base_candidate, keyword_stuffed_candidate, not_open_candidate


def test_detect_file_type_for_supported_inputs() -> None:
    assert detect_file_type("candidates.json") == "json"
    assert detect_file_type("candidates.jsonl") == "jsonl"
    assert detect_file_type("candidates.csv") == "csv"
    assert detect_file_type("candidates.jsonl.gz") == "jsonl.gz"


def test_iter_candidates_reads_json_array(tmp_path) -> None:
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps([base_candidate("CAND_JSON")]), encoding="utf-8")
    assert list(iter_candidates(path))[0]["candidate_id"] == "CAND_JSON"


def test_iter_candidates_reads_json_candidates_key(tmp_path) -> None:
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps({"candidates": [base_candidate("CAND_KEY")]}), encoding="utf-8")
    assert list(iter_candidates(path))[0]["candidate_id"] == "CAND_KEY"


def test_iter_candidates_reads_csv(tmp_path) -> None:
    path = tmp_path / "candidates.csv"
    path.write_text("candidate_id,summary,skills\nCAND_CSV,Python backend,Python;FastAPI\n", encoding="utf-8")
    assert list(iter_candidates(path))[0]["candidate_id"] == "CAND_CSV"


def test_load_normalized_candidates_reports_duplicates(tmp_path) -> None:
    path = tmp_path / "candidates.jsonl.gz"
    with gzip.open(path, "wt", encoding="utf-8") as handle:
        handle.write(json.dumps(base_candidate("CAND_DUP")) + "\n")
        handle.write(json.dumps(base_candidate("CAND_DUP")) + "\n")
    _, report = load_normalized_candidates(path)
    assert report.duplicate_candidate_ids == ("CAND_DUP",)


def test_normalize_candidate_maps_nested_fields() -> None:
    record = normalize_candidate({"id": "A1", "profile": {"summary": "AI backend", "location": "India"}, "technologies": ["Python"]})
    assert record.candidate_id == "A1"
    assert record.location == "India"
    assert record.skills == ("Python",)


def test_job_parser_extracts_role_matrix() -> None:
    matrix = parse_job_description("Senior GenAI backend engineer in India who shipped production APIs")
    assert "llm" in matrix.must_have_skills
    assert "backend" in matrix.must_have_skills
    assert "production" in matrix.strong_signal_skills
    assert "india" in matrix.location_requirements


def test_normalization_aliases_map_to_concepts() -> None:
    assert normalize_concept("Gen AI") == "llm"
    assert normalize_concept("JS") == "javascript"
    assert normalize_concept("Postgres") == "postgresql"


def test_negation_detects_negative_claims() -> None:
    assert is_negated("no production experience", "production")
    assert is_negated("not open to remote work", "open")


def test_evidence_graph_separates_claim_and_proof() -> None:
    graph = build_evidence_graph(score_candidate(base_candidate()))
    kinds = {item.claim_or_proof for item in graph}
    assert "claim" in kinds
    assert "proof" in kinds


def test_risk_detector_surfaces_keyword_stuffing() -> None:
    risks = detect_risks(score_candidate(keyword_stuffed_candidate()))
    assert any(risk.risk_type == "keyword_stuffing" for risk in risks)


def test_evidence_ledger_contains_interview_focus() -> None:
    ranked = rank_scored_candidates([score_candidate(base_candidate())], top_n=1)[0]
    ledger = build_evidence_ledger(score_candidate(base_candidate()), ranked)
    assert ledger.candidate_id == ranked.candidate_id
    assert ledger.interview_focus
    assert ledger.ranking_uses_role_relevant_evidence_only is True


def test_battle_card_is_recruiter_readable() -> None:
    scored = score_candidate(base_candidate())
    ranked = rank_scored_candidates([scored], top_n=1)[0]
    card = battle_card(scored, ranked)
    assert "Why shortlisted" in card
    assert "Interview focus" in card


def test_comparison_mentions_winner_and_uncertainty() -> None:
    good = score_candidate(base_candidate("A"))
    weak = score_candidate(not_open_candidate("B"))
    comparison = compare_scored(good, weak)
    assert comparison["winner"] == "A"
    assert "recruiter_should_verify" in comparison


def test_fairness_guard_removes_protected_fields() -> None:
    cleaned = role_relevant_record({"gender": "x", "religion": "y", "skills": ["Python"]})
    assert "gender" not in cleaned
    assert "religion" not in cleaned
    assert "skills" in cleaned


def test_evaluation_metrics_with_labels() -> None:
    ranked = ["A", "B", "C"]
    labels = {"A": 3, "C": 1}
    assert precision_at_k(ranked, set(labels), 2) == 0.5
    assert recall_at_k(ranked, set(labels), 3) == 1.0
    assert ndcg_at_k(ranked, labels, 3) > 0


def test_evaluation_without_labels_is_proxy() -> None:
    result = evaluate_ranked_ids(["A", "B"], labels=None, k=2)
    assert result["mode"] == "proxy"
