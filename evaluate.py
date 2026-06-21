from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.evaluation import evaluate_ranked_ids  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate ranking output. Uses labels only if supplied.")
    parser.add_argument("--job", help="Job description path")
    parser.add_argument("--candidates", help="Candidate dataset path")
    parser.add_argument("--ranking", required=True)
    parser.add_argument("--labels", help="Optional JSON mapping candidate_id to relevance")
    parser.add_argument("--output", default="outputs/evaluation_report.md")
    parser.add_argument("--k", type=int, default=50)
    args = parser.parse_args()
    ranking_payload = json.loads(Path(args.ranking).read_text(encoding="utf-8"))
    ranked_ids = [row["candidate_id"] for row in ranking_payload.get("rankings", [])]
    labels = json.loads(Path(args.labels).read_text(encoding="utf-8")) if args.labels else None
    metrics = evaluate_ranked_ids(ranked_ids, labels=labels, k=args.k)
    report = "# Evaluation Report\n\n```json\n" + json.dumps(metrics, indent=2) + "\n```\n"
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(report, encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
