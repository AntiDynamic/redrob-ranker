from __future__ import annotations

from .normalization import normalize_text

NEGATION_PATTERNS = (
    "no {concept}",
    "not {concept}",
    "without {concept}",
    "limited {concept}",
    "cannot {concept}",
    "can't {concept}",
    "unwilling to {concept}",
    "not willing to {concept}",
    "not open to {concept}",
)


def is_negated(text: object, concept: str) -> bool:
    haystack = normalize_text(text)
    normalized = normalize_text(concept)
    return any(pattern.format(concept=normalized) in haystack for pattern in NEGATION_PATTERNS)


def negated_concepts(text: object, concepts: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(concept for concept in concepts if is_negated(text, concept))
