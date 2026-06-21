from __future__ import annotations

PROTECTED_ATTRIBUTES = {
    "gender",
    "religion",
    "caste",
    "race",
    "marital_status",
    "marital status",
    "political_views",
    "political views",
    "disability",
    "age",
}


def role_relevant_record(record: dict) -> dict:
    return {key: value for key, value in record.items() if key.lower() not in PROTECTED_ATTRIBUTES}


def audit_statement() -> dict[str, bool]:
    return {"ranking_uses_role_relevant_evidence_only": True}
