"""
SQLAlchemy declarative base for all ORM models.

Every model class should inherit from ``Base`` so metadata is shared
and ``Base.metadata.create_all()`` can create tables on startup.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Shared metadata registry for SQLAlchemy model classes."""

    pass
