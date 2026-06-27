"""
Reusable column mixins for ORM models.

Shared timestamp columns keep ``created_at`` / ``updated_at`` definitions
consistent across models that track record lifecycle.
"""

from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class TimestampMixin:
    """
    Adds ``created_at`` and ``updated_at`` columns with timezone-aware datetimes.

    ``created_at`` is set once at insert time; ``updated_at`` is refreshed on
    every update via SQLAlchemy's ``onupdate`` hook.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
