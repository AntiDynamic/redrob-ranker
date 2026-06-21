from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.validation import validate_ranking_json, validate_submission  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generated Redrob ranking output.")
    parser.add_argument("submission", nargs="?", help="Path to submission.csv or ranked_candidates.json")
    parser.add_argument("--ranking", help="Path to ranked_candidates.json")
    parser.add_argument("--candidates", help="Candidate dataset path; accepted for checklist compatibility")
    parser.add_argument("--expected-rows", type=int)
    args = parser.parse_args()
    target = args.ranking or args.submission
    if not target:
        parser.error("provide a submission path or --ranking")

    try:
        if str(target).lower().endswith(".json"):
            validate_ranking_json(target, expected_rows=args.expected_rows)
        else:
            validate_submission(target, expected_rows=args.expected_rows or 100)
    except (OSError, ValueError) as exc:
        print(f"Invalid submission: {exc}", file=sys.stderr)
        return 1

    print(f"Submission is structurally valid: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
