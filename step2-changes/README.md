# Magic Kingdom Companion
Independent project, not affiliated with or endorsed by Disney.

## Run locally (Python 3.12)
    python -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements-dev.txt
    alembic upgrade head
    uvicorn app.main:app --reload                  # http://localhost:8000
Test: `ruff check . && pytest`

## Deploy
Push to GitHub (branches `main` and `staging`), then create a Render Blueprint from `render.yaml`.
Check Render's current plan pricing first. Secrets live in host environment variables, never in git.

## Standards
Ruff for lint and import order; every schema change is an Alembic migration; JSON logs to stdout
(unhandled errors are logged with traceback); no mock data presented as real.

## Render web service created by hand (without the Blueprint)
Set in the service's Environment tab: `APP_ENV=production` and `DATABASE_URL` (the Internal
Database URL of a Render Postgres in the same region). Set Health Check Path to `/api/health`.
For a throwaway preview only: `APP_ENV=staging`, `DATABASE_URL=sqlite:////tmp/preview.db`.
