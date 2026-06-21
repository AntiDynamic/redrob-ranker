from __future__ import annotations

import csv
import json
import sys
from dataclasses import asdict
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.battlecards import render_battlecards  # noqa: E402
from redrob_ranker.evidence_ledger import build_evidence_ledger  # noqa: E402
from redrob_ranker.evaluation import evaluate_ranked_ids  # noqa: E402
from redrob_ranker.scoring import rank_scored_candidates, score_candidates  # noqa: E402
from scripts.synthetic_evaluation import evaluate as evaluate_synthetic  # noqa: E402
from scripts.synthetic_evaluation import generate_cases  # noqa: E402


def main() -> int:
    output_dir = ROOT / "outputs"
    output_dir.mkdir(exist_ok=True)
    started = perf_counter()
    cases = generate_cases(per_archetype=5, seed=20260622)
    candidates = [case.candidate for case in cases]
    labels = {case.candidate["candidate_id"]: case.relevance for case in cases}
    scored = score_candidates(candidates)
    ranked = rank_scored_candidates(scored, top_n=min(50, len(scored)))
    by_id = {row.candidate_id: row for row in scored}
    ledgers = [build_evidence_ledger(by_id[row.candidate_id], row) for row in ranked]
    elapsed = perf_counter() - started

    ranking_payload = {
        "metadata": {
            "project": "EvidenceGraph Ranker",
            "created_at": "deterministic-demo",
            "candidate_count": len(candidates),
            "top_n": len(ranked),
            "runtime_seconds": round(elapsed, 4),
            "ranking_uses_role_relevant_evidence_only": True,
            "evaluation_mode": "synthetic_proxy",
        },
        "rankings": [asdict(ledger) | {"reasons": list(ledger.positive_evidence[:4])} for ledger in ledgers],
    }
    (output_dir / "ranked_candidates.json").write_text(json.dumps(ranking_payload, indent=2), encoding="utf-8")
    with (output_dir / "ranked_candidates.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["rank", "candidate_id", "final_score", "fit_score", "proof_score", "confidence_score", "hireability_score", "risk_score", "explanation"])
        writer.writeheader()
        writer.writerows([{key: getattr(ledger, key) for key in writer.fieldnames} for ledger in ledgers])
    (output_dir / "evidence_ledgers.json").write_text(json.dumps([asdict(ledger) for ledger in ledgers], indent=2), encoding="utf-8")
    (output_dir / "battlecards.md").write_text(render_battlecards(scored, ranked, top_n=10), encoding="utf-8")
    synthetic_metrics, _ = evaluate_synthetic(cases, top_n=len(ranked))
    proxy_metrics = evaluate_ranked_ids([row.candidate_id for row in ranked], labels, k=len(ranked))
    report = "# Evaluation Report\n\nThis is a synthetic/proxy evaluation because no real labeled dataset is present in this clone.\n\n"
    report += "## Synthetic archetype metrics\n\n```json\n" + json.dumps(synthetic_metrics, indent=2) + "\n```\n\n"
    report += "## Label-style metrics on synthetic relevance\n\n```json\n" + json.dumps(proxy_metrics, indent=2) + "\n```\n"
    (output_dir / "evaluation_report.md").write_text(report, encoding="utf-8")
    (output_dir / "data_quality_report.json").write_text(json.dumps({"mode": "synthetic_proxy", "candidate_count": len(candidates), "real_dataset_present": False}, indent=2), encoding="utf-8")
    (output_dir / "runtime_summary.json").write_text(json.dumps({"runtime_seconds": round(elapsed, 4), "candidate_count": len(candidates)}, indent=2), encoding="utf-8")
    print(f"Generated demo outputs in {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
