# Final Report

## What was built

EvidenceGraph Ranker is a judge-ready candidate ranking proof-of-concept. It ranks candidates by role fit, proof strength, confidence, hireability and risk instead of raw keyword overlap.

## Files created or expanded

- Flexible schema and ingestion: `schema.py`, expanded `io.py`
- Job intelligence: `job_understanding.py`, `normalization.py`, `negation.py`
- Evidence and risk: `evidence_graph.py`, `risk.py`, `evidence_ledger.py`
- Recruiter tools: `battlecards.py`, `comparison.py`, `evaluation.py`
- CLI tools: `rank.py`, `battlecards.py`, `compare.py`, `evaluate.py`, `demo.py`
- API: `api/main.py`, route modules and service layer
- Frontend: `frontend/` Next.js Recruiter Intelligence Console
- Docs: architecture, scoring, evidence graph, responsible ranking, evaluation and demo script
- Tests: expanded product-layer pytest suite

## Dataset status

No real dataset files are present in this clone. Therefore, real labeled metrics are not claimed. Demo/evaluation outputs are synthetic/proxy and are labelled that way.

## Commands to run

```bash
pip install -r requirements.txt
pytest -q
python demo.py
uvicorn api.main:app --reload
cd frontend
npm install
npm run dev
```

## Commands verified in this workspace

- `.venv\bin\python.exe -m pytest --rootdir . -q` → `60 passed`
- `.venv\bin\python.exe demo.py` → generated all required output files
- `.venv\bin\python.exe validate.py --ranking outputs\ranked_candidates.json --expected-rows 50` → valid
- `.venv\bin\python.exe -m compileall -q rank.py validate.py battlecards.py compare.py evaluate.py demo.py src api scripts tests` → passed
- FastAPI health via TestClient → `200 {"status": "ok", "project": "EvidenceGraph Ranker"}`
- `npm install` in `frontend/` → succeeded
- `npm run build` in `frontend/` → succeeded

`npm install` reported two transitive dependency audit findings. I did not run `npm audit fix --force` because it can introduce breaking upgrades; the Next.js production build still passes.

## Known limitations

- The UI is a lightweight demo console scaffold rather than a fully persisted production app.
- Real evaluation requires an official labeled dataset.
- The deterministic ranker is explainable and local, but can later be enhanced with embeddings or learning-to-rank.

## Best demo path

Run `python demo.py`, open the UI, show leaderboard, candidate evidence ledger, risk radar, comparison, evaluation report and exports.
