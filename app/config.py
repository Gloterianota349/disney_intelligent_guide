import os

ENVIRONMENTS = {"development", "staging", "production"}


def settings() -> dict:
    env = os.getenv("APP_ENV", "development")
    if env not in ENVIRONMENTS:
        raise RuntimeError(f"APP_ENV must be one of {sorted(ENVIRONMENTS)}")
    url = os.getenv("DATABASE_URL", "")
    if not url:
        if env != "development":
            raise RuntimeError("DATABASE_URL is required outside development")
        url = "sqlite:///./dev.db"
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            url = "postgresql+psycopg://" + url[len(prefix):]
    return {"env": env, "database_url": url, "log_level": os.getenv("LOG_LEVEL", "INFO")}
