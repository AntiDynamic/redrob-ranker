from __future__ import annotations

from .evidence_ledger import build_evidence_ledger
from .models import RankedCandidate, ScoredCandidate


def battle_card(scored: ScoredCandidate, ranked: RankedCandidate) -> str:
    ledger = build_evidence_ledger(scored, ranked)
    best = "; ".join(ledger.positive_evidence[:3]) or "Relevant evidence is limited."
    concern = "; ".join(ledger.risks[:2] or ledger.missing_evidence[:2]) or "No major risk surfaced from available fields."
    return (
        f"## Rank {ranked.rank}: {ranked.candidate_id}\n\n"
        f"- Final score: {ledger.final_score:.2f}\n"
        f"- Why shortlisted: {ledger.explanation}\n"
        f"- Best evidence: {best}\n"
        f"- Main concern: {concern}\n"
        f"- Why not ranked higher: {', '.join(ledger.missing_evidence) or 'Higher rank depends on stronger comparative proof.'}\n"
        f"- Interview focus: {'; '.join(ledger.interview_focus)}\n"
        f"- Hiring feasibility: hireability score {ledger.hireability_score:.1f}/100\n"
        f"- Risk summary: {'; '.join(ledger.risks) or 'No high-severity risk found.'}\n"
    )


def render_battlecards(scored_rows: list[ScoredCandidate], ranked_rows: list[RankedCandidate], top_n: int = 10) -> str:
    by_id = {row.candidate_id: row for row in scored_rows}
    cards = ["# Recruiter Battle Cards\n"]
    for ranked in ranked_rows[:top_n]:
        cards.append(battle_card(by_id[ranked.candidate_id], ranked))
    return "\n".join(cards)
