"""SQLAlchemy database engine, session factory, and FastAPI dependency."""

from collections.abc import Generator
from pathlib import Path

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.engine.url import make_url
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.core import config

SQLITE_MAX_INT64 = (1 << 63) - 1
SQLITE_BUSY_TIMEOUT_MS = 5000


class Base(DeclarativeBase):
    """Declarative base class for all ORM models."""


def create_db_engine(database_url: str) -> Engine:
    """Create a configured SQLAlchemy engine (with SQLite pragma & path handling)."""
    url = make_url(database_url)
    is_sqlite = url.get_backend_name() == "sqlite"
    is_in_memory = is_sqlite and (
        url.database in {None, "", ":memory:"} or url.query.get("mode") == "memory"
    )

    kwargs: dict = {}
    if is_sqlite:
        kwargs["connect_args"] = {"check_same_thread": False, "timeout": 30}
        if is_in_memory:
            kwargs["poolclass"] = StaticPool
        elif url.database and not url.database.startswith("file:"):
            db_file = Path(url.database)
            db_file.parent.mkdir(parents=True, exist_ok=True)

    db_engine = create_engine(database_url, **kwargs)

    if is_sqlite:

        @event.listens_for(db_engine, "connect")
        def _set_sqlite_pragma(dbapi_connection, _connection_record) -> None:
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute(f"PRAGMA busy_timeout={SQLITE_BUSY_TIMEOUT_MS}")
            if not is_in_memory:
                cursor.execute("PRAGMA journal_mode=WAL")
            cursor.close()
            # Enable full Unicode case-folding for LOWER() / ILIKE queries (e.g. Vietnamese).
            dbapi_connection.create_function(
                "LOWER", 1, lambda value: value.lower() if isinstance(value, str) else value
            )

    return db_engine


engine = create_db_engine(config.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db(target_engine: Engine | None = None) -> None:
    """Ensure ORM models are imported and all tables exist."""
    import app.models  # noqa: F401

    Base.metadata.create_all(bind=target_engine or engine)


def get_db() -> Generator[Session, None, None]:
    """Yield a transactional database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
