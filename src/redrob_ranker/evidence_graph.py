from __future__ import annotations

from .models import ScoredCandidate
from .schema import EvidenceItem


def build_evidence_graph(scored: ScoredCandidate) -> tuple[EvidenceItem, ...]:
    features = scored.features
    items: list[EvidenceItem] = []
    for skill in features.relevant_skills:
        items.append(
            EvidenceItem("skill evidence", skill, "skills/profile", skill, 0.55, 0.65, "positive", "claim", 1.0)
        )
    for concept in features.evidence_concepts:
        items.append(
            EvidenceItem(
                "semantic role fit evidence",
                concept,
                "career_history/projects/profile",
                concept,
                0.75,
                features.evidence_confidence,
                "positive",
                "proof" if concept in {"production", "ranking", "backend"} else "claim",
                2.0,
            )
        )
    for phrase in features.evidence_phrases[:8]:
        items.append(
            EvidenceItem("career history evidence", phrase, "career_history", phrase, 0.8, 0.8, "positive", "proof", 2.5)
        )
    if features.production_score > 0:
        items.append(
            EvidenceItem("production experience evidence", "production", "career_history", "shipped/deployed/live evidence", 0.9, 0.8, "positive", "proof", 3.0)
        )
    if features.leadership_score > 0:
        items.append(
            EvidenceItem("leadership and ownership evidence", "ownership", "career_history/profile", "led/owned/founded evidence", 0.7, 0.7, "positive", "proof", 1.5)
        )
    if features.logistics_score < 0.7:
        items.append(
            EvidenceItem("location and relocation evidence", "location mismatch", "profile/redrob_signals", features.location or "unclear", 0.7, 0.8, "negative", "proof", -4.0)
        )
    if features.availability_score < 0.7:
        items.append(
            EvidenceItem("availability evidence", "availability risk", "redrob_signals", "availability unclear or negative", 0.7, 0.7, "negative", "proof", -3.0)
        )
    if not features.evidence_phrases:
        items.append(
            EvidenceItem("missing evidence", "career proof missing", "career_history/projects", "unclear", 0.8, 0.9, "negative", "missing", -5.0)
        )
    return tuple(items)
