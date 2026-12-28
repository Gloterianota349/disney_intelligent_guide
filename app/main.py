import json
import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy import create_engine, text

from app.config import settings


class JsonFormatter(logging.Formatter):
    def format(self, record):
        out = {"time": self.formatTime(record), "level": record.levelname,
               "message": record.getMessage()}
        if record.exc_info:
            out["exception"] = self.formatException(record.exc_info)
        return json.dumps(out)


cfg = settings()
log = logging.getLogger("mk")
if not log.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    log.addHandler(handler)
log.setLevel(cfg["log_level"])
engine = create_engine(cfg["database_url"], pool_pre_ping=True)
app = FastAPI(title="Magic Kingdom Companion", version="0.1.0")


@app.exception_handler(Exception)
async def unhandled(request: Request, exc: Exception):
    log.error("unhandled error on %s", request.url.path, exc_info=exc)
    return JSONResponse({"error": "internal_error"}, status_code=500)


@app.get("/api/health")
def health():
    try:
        with engine.connect() as db:
            revision = db.execute(text("SELECT version_num FROM alembic_version")).scalar()
    except Exception:
        log.exception("database check failed")
        revision = None
    ok = revision is not None
    return JSONResponse(
        {"status": "ok" if ok else "degraded", "environment": cfg["env"],
         "version": app.version, "database": "ok" if ok else "unavailable",
         "schema_revision": revision},
        status_code=200 if ok else 503,
    )


@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")
