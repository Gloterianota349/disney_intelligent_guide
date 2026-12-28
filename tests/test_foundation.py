import importlib

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient


def client(monkeypatch, path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{path}")
    import app.main
    return TestClient(importlib.reload(app.main).app)


def test_health_ok_after_migration(monkeypatch, tmp_path):
    c = client(monkeypatch, tmp_path / "t.db")
    command.upgrade(Config("alembic.ini"), "head")
    body = c.get("/api/health").json()
    assert body["status"] == "ok" and body["schema_revision"] == "0001"


def test_health_degraded_without_schema(monkeypatch, tmp_path):
    assert client(monkeypatch, tmp_path / "e.db").get("/api/health").status_code == 503


def test_migration_is_reversible(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'm.db'}")
    cfg = Config("alembic.ini")
    command.upgrade(cfg, "head")
    command.downgrade(cfg, "base")
    command.upgrade(cfg, "head")


def test_production_requires_database_url(monkeypatch):
    from app.config import settings
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(RuntimeError):
        settings()


def test_home_page(monkeypatch, tmp_path):
    assert "Magic Kingdom Companion" in client(monkeypatch, tmp_path / "h.db").get("/").text
