from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.battlecards import render_battlecards  # noqa: E402
from redrob_ranker.io import iter_candidates  # noqa: E402
from redrob_ranker.scoring import rank_scored_candidates, score_candidates  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate recruiter battle cards.")
    parser.add_argument("--candidates", help="Candidate dataset used to score cards")
    parser.add_argument("--ranking", help="Existing ranking JSON; used for top-n order when available")
    parser.add_argument("--output", required=True)
    parser.add_argument("--top-n", type=int, default=10)
    args = parser.parse_args()
    if not args.candidates:
        parser.error("--candidates is required so cards can be grounded in raw candidate evidence")
    scored = score_candidates(iter_candidates(args.candidates))
    ranked = rank_scored_candidates(scored, top_n=min(args.top_n, len(scored)))
    output = render_battlecards(scored, ranked, top_n=args.top_n)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Wrote battle cards to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
