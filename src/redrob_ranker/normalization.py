from __future__ import annotations

import re

CONCEPT_ALIASES: dict[str, tuple[str, ...]] = {
    "llm": ("llm", "large language model", "large language models", "genai", "gen ai", "generative ai"),
    "machine learning": ("ml", "machine learning"),
    "javascript": ("js", "javascript", "node.js", "nodejs"),
    "postgresql": ("postgres", "postgresql"),
    "backend": ("backend", "back end", "api", "server side", "server-side"),
    "production": ("production", "deployment", "deployed", "shipped", "hosted", "live users"),
    "ownership": ("owner", "ownership", "founder", "led", "built from scratch"),
    "react": ("react", "next.js", "nextjs", "frontend", "ui"),
    "fastapi": ("fastapi", "python api"),
    "cloud": ("cloud", "aws", "gcp", "azure", "deployment", "hosted"),
    "ranking": ("ranking", "ranker", "recommendation", "relevance", "search"),
}


def normalize_text(text: object) -> str:
    value = "" if text is None else str(text)
    value = re.sub(r"[_/]+", " ", value.lower())
    value = re.sub(r"[^a-z0-9+#.\-\s]", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def normalize_concept(term: object) -> str:
    normalized = normalize_text(term)
    for concept, aliases in CONCEPT_ALIASES.items():
        if normalized == concept or normalized in aliases:
            return concept
    return normalized


def concepts_in_text(text: object) -> tuple[str, ...]:
    haystack = f" {normalize_text(text)} "
    found: list[str] = []
    for concept, aliases in CONCEPT_ALIASES.items():
        if any(f" {alias} " in haystack for alias in aliases + (concept,)):
            found.append(concept)
    return tuple(dict.fromkeys(found))
