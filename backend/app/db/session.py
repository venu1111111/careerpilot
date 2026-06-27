"""
SQLAlchemy engine and session management for SQLite.

Configures the database engine from ``settings.DATABASE_URL`` and exposes
``get_db`` as a FastAPI dependency for per-request sessions.
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

# Engine connects SQLAlchemy to the SQLite database file.
engine = create_engine(
    settings.DATABASE_URL,
    # Required for SQLite when used across threads (e.g. with FastAPI).
    connect_args={"check_same_thread": False},
)

# Factory that produces new ``Session`` instances bound to the engine.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Yield a database session and ensure it is closed after the request.

    Intended for use with ``Depends(get_db)`` in route handlers once
    endpoints need database access.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
