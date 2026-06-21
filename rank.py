from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date
from dataclasses import asdict
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from redrob_ranker.evidence_ledger import build_evidence_ledger  # noqa: E402
from redrob_ranker.io import iter_candidates, load_normalized_candidates, write_audit, write_debug_scores, write_submission  # noqa: E402
from redrob_ranker.scoring import rank_scored_candidates, score_candidates  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Rank Redrob challenge candidates.")
    parser.add_argument("--job", help="Path to job description text file")
    parser.add_argument("--candidates", required=True, help="Path to candidates JSON/JSONL/CSV/GZIP")
    parser.add_argument("--out", help="Output CSV path (legacy alias)")
    parser.add_argument("--output", help="Output JSON/CSV path")
    parser.add_argument("--top-n", type=int, default=100, help="Number of rows to emit")
    parser.add_argument(
        "--reference-date",
        type=date.fromisoformat,
        default=date(2026, 6, 17),
        help="Dataset snapshot date for recency signals (default: 2026-06-17)",
    )
    parser.add_argument("--debug-out", help="Optional local CSV with all scored candidates and component scores")
    parser.add_argument("--audit-out", help="Optional local CSV for reviewing the emitted top-N candidates")
    parser.add_argument("--audit", action="store_true", help="Include evidence ledgers in JSON output")
    args = parser.parse_args()

    started = perf_counter()
    output = args.output or args.out
    if not output:
        parser.error("provide --output or --out")
    normalized, quality = load_normalized_candidates(args.candidates)
    candidate_rows = [record.raw_record for record in normalized] or list(iter_candidates(args.candidates))
    scored = score_candidates(candidate_rows, reference_date=args.reference_date)
    if len(scored) < args.top_n:
        parser.error(f"requested --top-n {args.top_n}, but only {len(scored)} candidates were loaded")
    ranked = rank_scored_candidates(scored, top_n=args.top_n)
    elapsed = perf_counter() - started
    if str(output).lower().endswith(".json"):
        _write_ranked_json(scored, ranked, output, elapsed, args.top_n, include_audit=args.audit, quality=quality)
    else:
        write_submission(ranked, output)
    if args.debug_out:
        write_debug_scores(scored, args.debug_out)
    if args.audit_out:
        write_audit(ranked, {row.candidate_id: row for row in scored}, args.audit_out)
    print(f"Ranked {len(scored):,} candidates and wrote {len(ranked)} rows to {output} in {elapsed:.2f}s")
    return 0


def _write_ranked_json(scored, ranked, output, elapsed, top_n, include_audit=False, quality=None) -> None:
    by_id = {row.candidate_id: row for row in scored}
    rankings = []
    for row in ranked:
        scored_row = by_id[row.candidate_id]
        ledger = build_evidence_ledger(scored_row, row)
        payload = asdict(ledger)
        payload["reasons"] = list(ledger.positive_evidence[:4])
        rankings.append(payload)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(
        json.dumps(
            {
                "metadata": {
                    "project": "EvidenceGraph Ranker",
                    "candidate_count": len(scored),
                    "top_n": top_n,
                    "runtime_seconds": round(elapsed, 4),
                    "ranking_uses_role_relevant_evidence_only": True,
                    "data_quality": asdict(quality) if quality else None,
                },
                "rankings": rankings,
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    raise SystemExit(main())
