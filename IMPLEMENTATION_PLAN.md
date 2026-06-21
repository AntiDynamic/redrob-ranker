# EvidenceGraph Ranker Implementation Plan

## Repository and dataset audit

- Current workspace: `D:\Users\pares\Documents\redrob_ranker`
- Existing project state before this expansion: Python-only deterministic ranking engine with docs, synthetic evaluation, and 43 pytest tests.
- Current folder structure contains: `src/redrob_ranker`, `scripts`, `tests`, `docs`, root CLIs (`rank.py`, `validate.py`), and metadata files.
- Dataset files found in this clone: none. There is no `data/`, `dataset/`, `.json`, `.jsonl`, `.csv`, or `.gz` candidate dataset checked into the repository.
- Ground-truth labels found: none.

Because no real dataset or labels are present, the project will support real-file ingestion but evaluation reports generated from this clone must be clearly marked as synthetic/proxy evaluation. No real metrics will be claimed.

## Data fields supported by the schema adapter

The ingestion adapter will not assume one schema. It will map likely aliases into:

- candidate id: `candidate_id`, `id`, `candidateId`, `profile_id`, `user_id`
- profile text: `raw_text`, `summary`, `profile`, `headline`, `bio`, `about`, `description`
- skills: `skills`, `skill_set`, `technologies`, `tools`
- work history: `work_history`, `career_history`, `experience`, `employment`
- education: `education`, `degrees`, `academics`
- projects: `projects`, `portfolio`, `case_studies`
- location: `location`, `city`, `country`, nested profile location fields
- availability: `availability`, `open_to_work`, `notice_period`, recruiter/activity signals
- metadata: all non-mapped fields are preserved

Every normalized candidate will preserve `raw_record` for auditability.

## Implementation order

1. Add schema models and flexible IO/data-quality reporting.
2. Split job understanding, normalization, negation, risk, fairness, evidence graph, and evidence ledger into explicit modules.
3. Keep existing proven scoring logic but expose normalized 0-100 product scores and ledgers.
4. Add battle cards, candidate comparison, evaluation, and output generation commands.
5. Add FastAPI backend that wraps the Python engine.
6. Add a modern Next.js/Tailwind Recruiter Intelligence Console scaffold.
7. Add docs required for judging.
8. Add tests to reach at least 50 meaningful tests.
9. Run compile/tests/demo generation and document honest results in `FINAL_REPORT.md`.

## Acceptance notes

- No Streamlit will be added.
- No paid APIs are required.
- No placeholder-only outputs will be generated; demo outputs are created from deterministic synthetic data and labelled as synthetic/proxy.
- Explanations will only use evidence extracted from records; uncertain evidence is labelled as unclear or missing.
