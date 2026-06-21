# Architecture

EvidenceGraph Ranker has four layers:

1. Python ranking core in `src/redrob_ranker`
2. CLI tools for ranking, validation, battle cards, comparison, evaluation and demo output generation
3. FastAPI backend in `api`
4. Next.js Recruiter Intelligence Console in `frontend`

The API and UI do not contain scoring logic. They call the ranking core so command-line and web behavior stay consistent.
