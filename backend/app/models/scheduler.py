"""
Scheduler configuration model.

Defines when automated job-application runs should trigger for a user.
``run_time`` is the local time-of-day; ``timezone`` is an IANA zone name
(e.g. ``America/New_York``) used to interpret that time correctly.
"""

from __future__ import annotations

from datetime import time
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, Index, String, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.user import User


class Scheduler(Base):
    """
    Per-user automation schedule.

    A user may have multiple scheduler rows (e.g. different run times).
    ``enabled`` allows pausing a schedule without deleting it.
    """

    __tablename__ = "schedulers"
    __table_args__ = (
        Index("ix_schedulers_user_id", "user_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    run_time: Mapped[time] = mapped_column(Time, nullable=False)
    timezone: Mapped[str] = mapped_column(String(64), nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    user: Mapped[User] = relationship(back_populates="schedulers")
