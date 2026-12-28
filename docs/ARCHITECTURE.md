# Architecture (decision record 1)
Browser -> FastAPI (API and static pages) -> PostgreSQL (SQLite in local development).
- Python/FastAPI: same language as the later OR-Tools optimizer and prediction work.
- One deployable service, split into modules per domain as they are built.
- Plain HTML for now; revisit React/Next.js at Step 11.
- Environments: development, staging, production, selected by APP_ENV.
- External providers will be called server-side only, through cached adapters.
