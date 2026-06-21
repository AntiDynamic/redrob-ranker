from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.comparison import compare_scored  # noqa: E402
from redrob_ranker.io import iter_candidates  # noqa: E402
from redrob_ranker.scoring import score_candidates  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two candidates side by side.")
    parser.add_argument("--job", help="Job description path; accepted for CLI compatibility")
    parser.add_argument("--candidates", required=True)
    parser.add_argument("--a", required=True)
    parser.add_argument("--b", required=True)
    parser.add_argument("--output")
    args = parser.parse_args()
    scored = {row.candidate_id: row for row in score_candidates(iter_candidates(args.candidates))}
    if args.a not in scored or args.b not in scored:
        parser.error("Both --a and --b must exist in the candidate dataset")
    result = compare_scored(scored[args.a], scored[args.b])
    rendered = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
