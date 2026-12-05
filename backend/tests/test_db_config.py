"""Configuration tests for database, JWT, and CORS settings."""

import importlib
from pathlib import Path
import sys

import pytest
from sqlalchemy import text

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core import config
from app.core.database import create_db_engine, init_db


@pytest.fixture(autouse=True)
def restore_default_config(monkeypatch):
    """Ensure config module globals are restored to defaults after each test."""
    yield
    for name in (
        "DATABASE_URL",
        "JWT_SECRET_KEY",
        "JWT_EXPIRE_MINUTES",
        "CORS_ALLOW_ORIGINS",
    ):
        monkeypatch.delenv(name, raising=False)
    importlib.reload(config)


def reload_config(monkeypatch, **values):
    for name in (
        "DATABASE_URL",
        "JWT_SECRET_KEY",
        "JWT_EXPIRE_MINUTES",
        "CORS_ALLOW_ORIGINS",
    ):
        monkeypatch.delenv(name, raising=False)
    for name, value in values.items():
        monkeypatch.setenv(name, str(value))
    return importlib.reload(config)


def test_database_url_defaults_under_project_backend_and_supports_override(
    monkeypatch, tmp_path: Path
) -> None:
    cfg = reload_config(monkeypatch)
    assert cfg.DATABASE_URL.startswith("sqlite:///")
    assert cfg.DATABASE_URL.endswith("backend/ecosort.db")

    custom_url = f"sqlite:///{(tmp_path / 'custom.db').as_posix()}"
    cfg_override = reload_config(monkeypatch, DATABASE_URL=custom_url)
    assert cfg_override.DATABASE_URL == custom_url


def test_jwt_expire_minutes_defaults_and_validates_positive_int(monkeypatch) -> None:
    cfg = reload_config(monkeypatch)
    assert cfg.JWT_EXPIRE_MINUTES == 1440
    assert cfg.JWT_ALGORITHM == "HS256"

    cfg_custom = reload_config(monkeypatch, JWT_EXPIRE_MINUTES="60")
    assert cfg_custom.JWT_EXPIRE_MINUTES == 60

    for bad in ("0", "-10", "abc", "1.5"):
        with pytest.raises(RuntimeError, match="JWT_EXPIRE_MINUTES must be a positive integer"):
            reload_config(monkeypatch, JWT_EXPIRE_MINUTES=bad)


def test_cors_allow_origins_parses_comma_separated_list(monkeypatch) -> None:
    cfg_default = reload_config(monkeypatch)
    assert "http://localhost:5173" in cfg_default.CORS_ALLOW_ORIGINS
    assert "http://127.0.0.1:5173" in cfg_default.CORS_ALLOW_ORIGINS

    cfg_custom = reload_config(
        monkeypatch,
        CORS_ALLOW_ORIGINS=" https://ecosort.example.com , http://localhost:3000 ",
    )
    assert cfg_custom.CORS_ALLOW_ORIGINS == [
        "https://ecosort.example.com",
        "http://localhost:3000",
    ]


def test_sqlite_engine_enables_foreign_keys_and_init_db_creates_tables(tmp_path: Path) -> None:
    db_file = tmp_path / "nested" / "ecosort_test.db"
    engine = create_db_engine(f"sqlite:///{db_file.as_posix()}")
    try:
        init_db(target_engine=engine)
        assert db_file.is_file()
        with engine.connect() as conn:
            fk_enabled = conn.execute(text("PRAGMA foreign_keys")).scalar()
            assert fk_enabled == 1
            busy_timeout = conn.execute(text("PRAGMA busy_timeout")).scalar()
            assert busy_timeout >= 5000
            journal_mode = conn.execute(text("PRAGMA journal_mode")).scalar()
            assert str(journal_mode).lower() == "wal"
            tables = {
                row[0]
                for row in conn.execute(
                    text("SELECT name FROM sqlite_master WHERE type='table'")
                )
            }
            assert {"users", "classification_history"}.issubset(tables)
    finally:
        engine.dispose()


def test_sqlite_engine_supports_explicit_pysqlite_driver_and_memory_urls(tmp_path: Path) -> None:
    nested_db = tmp_path / "driver_nested" / "pysqlite.db"
    file_engine = create_db_engine(f"sqlite+pysqlite:///{nested_db.as_posix()}")
    try:
        init_db(target_engine=file_engine)
        assert nested_db.is_file()
    finally:
        file_engine.dispose()

    mem_engine = create_db_engine("sqlite+pysqlite:///:memory:")
    try:
        assert mem_engine.pool.__class__.__name__ == "StaticPool"
        init_db(target_engine=mem_engine)
    finally:
        mem_engine.dispose()


@pytest.mark.parametrize("bad_secret", ["", "   "])
def test_jwt_secret_key_cannot_be_blank_when_set(monkeypatch, bad_secret: str) -> None:
    with pytest.raises(RuntimeError, match="JWT_SECRET_KEY must not be empty"):
        reload_config(monkeypatch, JWT_SECRET_KEY=bad_secret)


def test_sqlite_engine_supports_file_uri_and_sets_busy_timeout(tmp_path: Path) -> None:
    uri_engine = create_db_engine("sqlite:///file:sub/memdb?mode=memory&cache=shared&uri=true")
    try:
        with uri_engine.connect() as conn:
            busy_timeout = conn.execute(text("PRAGMA busy_timeout")).scalar()
            assert isinstance(busy_timeout, int) and busy_timeout >= 5000
    finally:
        uri_engine.dispose()
