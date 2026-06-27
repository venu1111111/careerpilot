"""
Execution history audit model.

Append-only log of automation runs. ``portal_name`` is stored as plain text
so history remains readable even if the corresponding ``JobPortal`` row is
deleted later.
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Index, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.user import User


class ExecutionHistory(Base):
    """
    Record of a single automation execution attempt.

    ``status`` holds a short outcome label (e.g. ``success``, ``failed``).
    ``message`` may contain error details or a human-readable summary.
    ``finished_at`` is nullable while a run is still in progress.
    """

    __tablename__ = "execution_histories"
    __table_args__ = (
        Index("ix_execution_histories_user_id", "user_id"),
        Index("ix_execution_histories_user_id_started_at", "user_id", "started_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    portal_name: Mapped[str] = mapped_column(String(128), nullable=False)
    status: Mapped[str] = mapped_column(String(64), nullable=False)
    message: Mapped[str | None] = mapped_column(Text, nullable=True)
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    user: Mapped[User] = relationship(back_populates="execution_histories")
