# Submission: EvidenceGraph Ranker

## Problem

Recruiters need shortlist quality, not just resume search. Keyword filters miss candidates whose fit is expressed through projects, work history, ownership, production experience or hiring feasibility.

## Solution

EvidenceGraph Ranker converts each candidate into role-relevant evidence, scores the evidence across fit, proof, confidence, hireability and risk, then returns an explainable ranked shortlist.

## Differentiation

- Evidence graph instead of keyword count
- Claimed skill vs proven skill separation
- Negation and risk detection
- Hireability and location feasibility scoring
- Recruiter-readable evidence ledgers and battle cards
- Candidate comparison engine
- Responsible ranking guard
- Local deterministic execution with no paid API

## Architecture

- Python ranking core: `src/redrob_ranker`
- CLI tools: `rank.py`, `validate.py`, `battlecards.py`, `compare.py`, `evaluate.py`, `demo.py`
- Backend: FastAPI in `api`
- Frontend: Next.js Recruiter Intelligence Console in `frontend`
- Docs and evaluation reports in `docs` and `outputs`

## Ranking methodology

The ranker scores:

- role skill match
- semantic concept match
- proof of work
- production/shipping evidence
- seniority and ownership
- availability and location fit
- evidence completeness
- risks and negation penalties

Weights are configurable in `src/redrob_ranker/config.py`.

## Explainability

Every ranked candidate receives an evidence ledger containing:

- positive evidence
- negative evidence
- missing evidence
- risks
- interview focus
- explanation

The system does not invent candidate evidence. If evidence is unclear or missing, the output says so.

## Validation

`validate.py` supports both legacy CSV submission files and the product JSON ranking output.

## Evaluation

If labels are available, the evaluator calculates Precision@K, Recall@K and NDCG@K.

No real labeled dataset is present in this clone, so demo reports are synthetic/proxy only and are labelled that way.

## Runtime and compute

The system is lightweight and local:

- no paid APIs
- no model downloads
- deterministic output
- fast Python execution

## Responsible AI notes

The ranker ignores protected/irrelevant personal attributes such as gender, religion, caste, race, marital status, political views, disability and unrelated personal details. Ranking output includes `ranking_uses_role_relevant_evidence_only: true`.

## Verified commands

```bash
python demo.py
python validate.py --ranking outputs/ranked_candidates.json --expected-rows 50
pytest -q
python -m compileall -q rank.py validate.py battlecards.py compare.py evaluate.py demo.py src api scripts tests
```

Verified test result:

```text
60 passed
```
