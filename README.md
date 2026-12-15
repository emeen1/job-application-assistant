# job-application-assistant

An AI assistant that reads a CV and job offers, answers questions about them with citations,
and computes an explainable match score in plain Python. Work in progress: foundation only.

## Run it

Requires Docker.

```bash
cp .env.example .env
docker compose up -d --build
curl http://localhost:8000/health   # {"status":"ok","database":"ok"}
```

API docs: http://localhost:8000/docs

## Develop

Requires Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate           # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt

ruff check . && ruff format --check .
pytest -m "not integration"         # unit tests, no database
docker compose up -d db && pytest   # all tests
```
