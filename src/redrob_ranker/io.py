from __future__ import annotations

import csv
import gzip
import json
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping

from .models import RankedCandidate, ScoredCandidate
from .schema import CandidateRecord, DataQualityReport

HEADER = ["candidate_id", "rank", "score", "reasoning"]
DEBUG_HEADER = [
    "candidate_id",
    "score",
    "role",
    "seniority",
    "retrieval",
    "ranking",
    "evaluation",
    "profile_evidence",
    "skills",
    "product",
    "production",
    "engineering",
    "leadership",
    "confidence",
    "availability",
    "logistics",
    "risk",
    "current_title",
    "years_of_experience",
    "location",
    "country",
    "relevant_skill_count",
    "evidence_phrases",
    "evidence_concepts",
    "risk_flags",
]
AUDIT_HEADER = ["candidate_id", "rank", "score", "verdict", "reason", "fix_needed"]


def detect_file_type(path: str | Path) -> str:
    candidate_path = Path(path)
    suffixes = "".join(candidate_path.suffixes).lower()
    if suffixes.endswith(".jsonl.gz"):
        return "jsonl.gz"
    if candidate_path.suffix.lower() == ".jsonl":
        return "jsonl"
    if candidate_path.suffix.lower() == ".csv":
        return "csv"
    if candidate_path.suffix.lower() == ".json":
        return "json"
    if candidate_path.suffix.lower() == ".gz":
        return "jsonl.gz"
    return "jsonl"


def iter_candidates(path: str | Path) -> Iterator[dict]:
    file_type = detect_file_type(path)
    if file_type == "csv":
        yield from _iter_csv(path)
    elif file_type == "json":
        yield from _iter_json(path)
    else:
        yield from _iter_jsonl(path)


def _iter_jsonl(path: str | Path) -> Iterator[dict]:
    candidate_path = Path(path)
    opener = gzip.open if candidate_path.suffix == ".gz" else open
    with opener(candidate_path, "rt", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if line.strip():
                try:
                    candidate = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(
                        f"Invalid JSON in {candidate_path} at line {line_number}: {exc.msg}"
                    ) from exc
                if not isinstance(candidate, dict):
                    raise ValueError(
                        f"Expected a JSON object in {candidate_path} at line {line_number}"
                    )
                yield candidate


def _iter_json(path: str | Path) -> Iterator[dict]:
    candidate_path = Path(path)
    try:
        payload = json.loads(candidate_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {candidate_path}: {exc.msg}") from exc
    records = payload.get("candidates") if isinstance(payload, dict) else payload
    if isinstance(records, dict):
        records = [records]
    if not isinstance(records, list):
        raise ValueError(f"Expected JSON object/list or a 'candidates' list in {candidate_path}")
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Expected candidate object at item {index} in {candidate_path}")
        yield record


def _iter_csv(path: str | Path) -> Iterator[dict]:
    candidate_path = Path(path)
    with candidate_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for line_number, row in enumerate(reader, start=2):
            if not row:
                continue
            if None in row:
                raise ValueError(f"Malformed CSV row in {candidate_path} at line {line_number}")
            yield dict(row)


ID_FIELDS = ("candidate_id", "id", "candidateId", "profile_id", "user_id")
NAME_FIELDS = ("name", "full_name", "candidate_name")
TEXT_FIELDS = ("raw_text", "summary", "headline", "bio", "about", "description")
SKILL_FIELDS = ("skills", "skill_set", "technologies", "tools")
WORK_FIELDS = ("work_history", "career_history", "experience", "employment")
PROJECT_FIELDS = ("projects", "portfolio", "case_studies")
EDU_FIELDS = ("education", "degrees", "academics")
LOCATION_FIELDS = ("location", "city", "country")
AVAILABILITY_FIELDS = ("availability", "open_to_work", "notice_period")


def normalize_candidate(record: Mapping[str, Any], fallback_id: str | None = None) -> CandidateRecord:
    data = dict(record)
    candidate_id = str(_first(data, ID_FIELDS) or fallback_id or "").strip()
    name = _string_or_none(_first(data, NAME_FIELDS))
    raw_text_parts = [_first(data, TEXT_FIELDS), _first_nested(data, ("profile",), TEXT_FIELDS + LOCATION_FIELDS)]
    raw_text = "\n".join(_flatten_text(part) for part in raw_text_parts if part)
    skills = tuple(_flatten_list(_first(data, SKILL_FIELDS)))
    work_history = tuple(_dict_list(_first(data, WORK_FIELDS)))
    projects = tuple(_dict_list(_first(data, PROJECT_FIELDS)))
    education = tuple(_dict_list(_first(data, EDU_FIELDS)))
    location = _string_or_none(_first(data, LOCATION_FIELDS) or _first_nested(data, ("profile",), LOCATION_FIELDS))
    availability = _string_or_none(_first(data, AVAILABILITY_FIELDS) or _first_nested(data, ("redrob_signals",), AVAILABILITY_FIELDS))
    mapped = set(ID_FIELDS + NAME_FIELDS + TEXT_FIELDS + SKILL_FIELDS + WORK_FIELDS + PROJECT_FIELDS + EDU_FIELDS + LOCATION_FIELDS + AVAILABILITY_FIELDS)
    metadata = {key: value for key, value in data.items() if key not in mapped}
    return CandidateRecord(
        candidate_id=candidate_id,
        name=name,
        raw_text=raw_text,
        skills=skills,
        work_history=work_history,
        projects=projects,
        education=education,
        location=location,
        availability=availability,
        metadata=metadata,
        raw_record=data,
    )


def candidate_record_to_engine_dict(candidate: CandidateRecord) -> dict[str, Any]:
    record = dict(candidate.raw_record)
    record.setdefault("candidate_id", candidate.candidate_id)
    profile = dict(record.get("profile") or {})
    if candidate.name:
        profile.setdefault("name", candidate.name)
    if candidate.location:
        profile.setdefault("location", candidate.location)
    if candidate.raw_text:
        profile.setdefault("headline", candidate.raw_text)
    record["profile"] = profile
    if candidate.skills:
        record.setdefault("skills", list(candidate.skills))
    if candidate.work_history:
        record.setdefault("career_history", list(candidate.work_history))
    if candidate.projects:
        record.setdefault("projects", list(candidate.projects))
    if candidate.education:
        record.setdefault("education", list(candidate.education))
    signals = dict(record.get("redrob_signals") or {})
    if candidate.availability:
        signals.setdefault("availability", candidate.availability)
    record["redrob_signals"] = signals
    return record


def load_normalized_candidates(path: str | Path) -> tuple[list[CandidateRecord], DataQualityReport]:
    rows = list(iter_candidates(path))
    records: list[CandidateRecord] = []
    seen: set[str] = set()
    duplicates: list[str] = []
    missing = 0
    for index, row in enumerate(rows, start=1):
        record = normalize_candidate(row, fallback_id=f"ROW_{index:06d}")
        if not record.candidate_id:
            missing += 1
        elif record.candidate_id in seen:
            duplicates.append(record.candidate_id)
        seen.add(record.candidate_id)
        records.append(record)
    report = DataQualityReport(
        source_path=str(path),
        detected_format=detect_file_type(path),
        total_records=len(records),
        duplicate_candidate_ids=tuple(sorted(set(duplicates))),
        missing_candidate_ids=missing,
        mapped_fields={
            "candidate_id": ID_FIELDS,
            "raw_text": TEXT_FIELDS,
            "skills": SKILL_FIELDS,
            "work_history": WORK_FIELDS,
            "education": EDU_FIELDS,
            "projects": PROJECT_FIELDS,
            "location": LOCATION_FIELDS,
            "availability": AVAILABILITY_FIELDS,
        },
        warnings=tuple(["No candidate records found"] if not records else []),
    )
    return records, report


def _first(data: Mapping[str, Any], keys: tuple[str, ...]) -> Any:
    for key in keys:
        if key in data and data[key] not in (None, ""):
            return data[key]
    return None


def _first_nested(data: Mapping[str, Any], parents: tuple[str, ...], keys: tuple[str, ...]) -> Any:
    for parent in parents:
        nested = data.get(parent)
        if isinstance(nested, Mapping):
            value = _first(nested, keys)
            if value not in (None, ""):
                return value
    return None


def _string_or_none(value: Any) -> str | None:
    return None if value in (None, "") else str(value)


def _flatten_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [item.strip() for item in value.replace(";", ",").split(",") if item.strip()]
    if isinstance(value, list | tuple):
        return [str(item.get("name", item)) if isinstance(item, dict) else str(item) for item in value]
    return [str(value)]


def _dict_list(value: Any) -> list[dict[str, Any]]:
    if value is None:
        return []
    if isinstance(value, list | tuple):
        return [dict(item) if isinstance(item, Mapping) else {"description": str(item)} for item in value]
    if isinstance(value, Mapping):
        return [dict(value)]
    return [{"description": str(value)}]


def _flatten_text(value: Any) -> str:
    if isinstance(value, Mapping):
        return " ".join(_flatten_text(item) for item in value.values())
    if isinstance(value, list | tuple):
        return " ".join(_flatten_text(item) for item in value)
    return str(value)


def write_submission(rows: Iterable[RankedCandidate], output_path: str | Path) -> None:
    path = Path(output_path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        for row in rows:
            writer.writerow([row.candidate_id, row.rank, f"{row.score:.4f}", row.reasoning])


def write_debug_scores(rows: Iterable[ScoredCandidate], output_path: str | Path) -> None:
    path = Path(output_path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(DEBUG_HEADER)
        for row in sorted(rows, key=lambda item: (-item.score, item.candidate_id)):
            features = row.features
            components = row.components
            writer.writerow(
                [
                    row.candidate_id,
                    f"{row.score:.4f}",
                    f"{components.role:.4f}",
                    f"{components.seniority:.4f}",
                    f"{components.retrieval:.4f}",
                    f"{components.ranking:.4f}",
                    f"{components.evaluation:.4f}",
                    f"{components.profile_evidence:.4f}",
                    f"{components.skills:.4f}",
                    f"{components.product:.4f}",
                    f"{components.production:.4f}",
                    f"{components.engineering:.4f}",
                    f"{components.leadership:.4f}",
                    f"{components.confidence:.4f}",
                    f"{components.availability:.4f}",
                    f"{components.logistics:.4f}",
                    f"{components.risk:.4f}",
                    features.current_title,
                    f"{features.years_of_experience:.1f}",
                    features.location,
                    features.country,
                    features.relevant_skill_count,
                    "; ".join(features.evidence_phrases),
                    "; ".join(features.evidence_concepts),
                    "; ".join(features.risk_flags),
                ]
            )


def write_audit(
    ranked_rows: Iterable[RankedCandidate],
    scored_by_id: Mapping[str, ScoredCandidate],
    output_path: str | Path,
) -> None:
    path = Path(output_path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(AUDIT_HEADER)
        for row in ranked_rows:
            scored = scored_by_id[row.candidate_id]
            verdict, reason, fix_needed = _audit_verdict(scored)
            writer.writerow([row.candidate_id, row.rank, f"{row.score:.4f}", verdict, reason, fix_needed])


def _audit_verdict(scored: ScoredCandidate) -> tuple[str, str, str]:
    features = scored.features
    components = scored.components
    major_risks = {
        "keyword-stuffed profile",
        "generic AI without shipped retrieval evidence",
        "non-target ML domain",
        "outside India",
        "stale profile",
        "low recruiter response",
    }
    risk_hits = [flag for flag in features.risk_flags if flag in major_risks]
    evidence_total = components.retrieval + components.ranking + components.evaluation
    strong_evidence = evidence_total >= 24
    moderate_evidence = evidence_total >= 18
    good_logistics = "outside India" not in features.risk_flags and components.logistics >= 6
    good_availability = components.availability >= 14

    if strong_evidence and good_logistics and good_availability and not risk_hits:
        return "A", "Recruiter-trustable production search/ranking fit.", ""
    if risk_hits:
        return "C", "Weak top-100 confidence due to evidence or risk flags.", "; ".join(risk_hits)
    if not moderate_evidence:
        return "B", "Plausible fit; manually review evidence depth.", "review evidence depth"
    return "B", "Plausible fit with one or more calibration concerns.", "; ".join(features.risk_flags)
