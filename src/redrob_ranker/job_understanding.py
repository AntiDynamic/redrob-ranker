from __future__ import annotations

from .normalization import concepts_in_text, normalize_text
from .schema import RoleRequirementMatrix


def parse_job_description(job_text: str) -> RoleRequirementMatrix:
    text = normalize_text(job_text)
    concepts = concepts_in_text(text)
    must = tuple(c for c in concepts if c in {"backend", "llm", "machine learning", "ranking", "react", "fastapi"})
    strong = tuple(c for c in concepts if c in {"production", "cloud", "postgresql", "ownership"})
    good = tuple(c for c in concepts if c not in set(must + strong))
    seniority = tuple(word for word in ("senior", "lead", "principal", "founding", "staff") if word in text)
    domains = tuple(word for word in ("recruiting", "talent", "marketplace", "search", "recommendation", "saas") if word in text)
    production = tuple(word for word in ("production", "shipped", "deployed", "live users") if word in text)
    leadership = tuple(word for word in ("ownership", "lead", "founder", "built from scratch") if word in text)
    locations = tuple(word for word in ("india", "remote", "hybrid", "bangalore", "bengaluru", "delhi", "mumbai") if word in text)
    availability = tuple(word for word in ("immediate", "available", "notice period", "open to work") if word in text)
    blockers = tuple(word for word in ("unwilling to relocate", "not available", "no production") if word in text)
    return RoleRequirementMatrix(
        must_have_skills=must,
        strong_signal_skills=strong,
        good_to_have_skills=good,
        seniority_expectations=seniority,
        domain_expectations=domains,
        production_expectations=production,
        leadership_expectations=leadership,
        location_requirements=locations,
        availability_requirements=availability,
        risk_blockers=blockers,
        raw_text=job_text,
    )
